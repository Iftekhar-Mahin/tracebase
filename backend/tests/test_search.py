import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from sqlalchemy.orm import Session
from backend.database import SessionLocal, engine, Base
from backend.models.models import Project, FileChunk
from backend.services.file_service import index_project_files
from backend.services.embedding_service import search_chunks

def main():
    print("=== Tracebase Semantic Search & Memory Engine Test ===")
    
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        # Find the project from Phase 1 test
        project = db.query(Project).filter(Project.name == "Tracebase").first()
        if not project:
            print("Project 'Tracebase' not found. Please run test_indexing.py first.")
            sys.exit(1)
            
        print(f"Indexing files for project '{project.name}' (ID: {project.id})...")
        print("This might take a minute as we download the embedding model and index files...")
        
        index_project_files(db, project)
        
        chunks_count = db.query(FileChunk).filter(FileChunk.file_id.in_(
            [f.id for f in project.files]
        )).count()
        print(f"Successfully generated embeddings for {chunks_count} file chunks!")
        
        # Test semantic search
        print("\n--- Testing Semantic Search ---")
        queries = [
            "How do we configure database connection?",
            "FastAPI routers",
            "Next.js dashboard UI"
        ]
        
        for q in queries:
            print(f"\nQuery: '{q}'")
            results = search_chunks(db, project.id, q, top_k=3)
            for idx, res in enumerate(results):
                print(f"  {idx+1}. {res['file_path']} (Score: {res['similarity_score']:.3f})")
                print(f"     Preview: {res['content'][:100].replace(chr(10), ' ')}...")
                
    except Exception as e:
        print(f"\nAn error occurred during verification: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    main()
