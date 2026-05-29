from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.models import Project
from backend.services.embedding_service import search_chunks
from backend.api.schemas import SearchResponse

router = APIRouter(prefix="/search", tags=["search"])

@router.get("/{project_id}", response_model=SearchResponse)
def semantic_search(
    project_id: int, 
    q: str = Query(..., min_length=3),
    limit: int = Query(5, ge=1, le=20),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    try:
        results = search_chunks(db, project_id=project_id, query=q, top_k=limit)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")
        
    return SearchResponse(query=q, results=results)
