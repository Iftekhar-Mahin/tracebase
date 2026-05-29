import os
from sqlalchemy.orm import Session
from backend.models.models import Project, File, FileChunk
from backend.services.embedding_service import embed_text

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP):
    """Splits text into chunks of `chunk_size` characters with `overlap`."""
    if not text:
        return []
    chunks = []
    i = 0
    while i < len(text):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks

def index_project_files(db: Session, project: Project):
    """
    Reads files from the disk, chunks them, generates embeddings, 
    and saves FileChunks to the database.
    """
    # Get all active files for the project
    files = db.query(File).filter(File.project_id == project.id).all()
    
    # We only process files with known readable extensions for now
    supported_extensions = {
        '.py', '.ts', '.tsx', '.js', '.jsx', '.html', '.css', 
        '.md', '.txt', '.json', '.yaml', '.yml'
    }
    
    for f in files:
        if f.extension and f.extension.lower() not in supported_extensions:
            continue
            
        # Check if already embedded to save time (naive check: if it has chunks)
        existing_chunks = db.query(FileChunk).filter(FileChunk.file_id == f.id).count()
        if existing_chunks > 0:
            continue # Skip already indexed files for Phase 2 MVP
            
        full_path = os.path.join(project.path, f.path).replace('\\', '/')
        if not os.path.exists(full_path) or not os.path.isfile(full_path):
            continue
            
        try:
            with open(full_path, 'r', encoding='utf-8') as content_file:
                content = content_file.read()
                
            chunks = chunk_text(content)
            for idx, chunk in enumerate(chunks):
                embedding = embed_text(chunk)
                
                db_chunk = FileChunk(
                    file_id=f.id,
                    chunk_index=idx,
                    content=chunk,
                    embedding=embedding
                )
                db.add(db_chunk)
            
            db.commit()
            
        except Exception as e:
            # Skip unreadable files (e.g. binary disguised as text)
            db.rollback()
            continue
