from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.models import Commit, Project
from backend.api.schemas import CommitResponse

router = APIRouter(prefix="/commits", tags=["commits"])

@router.get("/{project_id}", response_model=List[CommitResponse])
def get_project_commits(
    project_id: int, 
    limit: int = Query(50, ge=1, le=100), 
    skip: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    commits = (
        db.query(Commit)
        .filter(Commit.project_id == project_id)
        .order_by(Commit.authored_datetime.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    return commits
