import numpy as np
from sqlalchemy.orm import Session
from backend.models.models import FileChunk, File
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Any

# Initialize model lazily to avoid loading it when simply importing the module
_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def embed_text(text: str) -> List[float]:
    """Generates an embedding vector for a given text."""
    model = get_model()
    # SentenceTransformers returns a numpy array, convert to list for JSON serialization
    embedding = model.encode(text)
    return embedding.tolist()

def search_chunks(db: Session, project_id: int, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """Performs semantic search using pure Python/NumPy cosine similarity on SQLite JSON fallback."""
    query_vector = embed_text(query)
    
    # Retrieve all chunks for the given project
    # Since we are using SQLite fallback, we pull them into memory.
    # For small to medium local projects, this is extremely fast.
    chunks = (
        db.query(FileChunk, File.path)
        .join(File, FileChunk.file_id == File.id)
        .filter(File.project_id == project_id)
        .all()
    )
    
    if not chunks:
        return []
        
    chunk_records = []
    embeddings = []
    
    for chunk, file_path in chunks:
        if chunk.embedding is not None:
            chunk_records.append({
                "id": chunk.id,
                "file_path": file_path,
                "chunk_index": chunk.chunk_index,
                "content": chunk.content
            })
            embeddings.append(chunk.embedding)
            
    if not embeddings:
        return []
        
    # Calculate cosine similarity using scikit-learn
    # We reshape query to (1, D) and compare against (N, D) embeddings array
    embeddings_matrix = np.array(embeddings)
    query_matrix = np.array([query_vector])
    
    similarities = cosine_similarity(query_matrix, embeddings_matrix)[0]
    
    # Get top K indices
    top_indices = np.argsort(similarities)[::-1][:top_k]
    
    results = []
    for idx in top_indices:
        # Only return if similarity is somewhat reasonable, e.g., > 0.1
        if similarities[idx] > 0.1:
            record = chunk_records[idx]
            record["similarity_score"] = float(similarities[idx])
            results.append(record)
            
    return results
