import os
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.models import Project
from backend.api.schemas import ProjectCreate, ProjectResponse
from backend.services.git_service import verify_git_repository, index_repository

router = APIRouter(prefix="/projects", tags=["projects"])

def run_indexing(project_id: int):
    # Retrieve a new db session for background execution
    from backend.database import SessionLocal
    db = SessionLocal()
    try:
        project = db.query(Project).filter(Project.id == project_id).first()
        if project:
            index_repository(db, project)
    finally:
        db.close()

@router.post("/", response_model=ProjectResponse)
def create_project(project_data: ProjectCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    # Standardize the absolute path slashes to standard format
    abs_path = os.path.abspath(project_data.path).replace('\\', '/')
    
    # Check if project already exists
    existing = db.query(Project).filter(Project.path == abs_path).first()
    if existing:
        raise HTTPException(status_code=400, detail="Repository already connected")
        
    # Verify path is a git repo
    if not verify_git_repository(abs_path):
        raise HTTPException(status_code=400, detail="Provided path is not a valid local Git repository")
        
    # Name fallback to the directory name
    name = project_data.name or os.path.basename(abs_path.rstrip('/')) or "unnamed-repo"
    
    project = Project(
        name=name,
        path=abs_path,
        is_indexing=False
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    
    # Trigger background indexing
    background_tasks.add_task(run_indexing, project.id)
    
    return project

@router.get("/", response_model=List[ProjectResponse])
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()

@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.post("/{project_id}/refresh", response_model=ProjectResponse)
def refresh_project(project_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    if project.is_indexing:
        raise HTTPException(status_code=400, detail="Project is currently indexing")
        
    background_tasks.add_task(run_indexing, project.id)
    return project

@router.delete("/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    db.delete(project)
    db.commit()
    return {"message": "Project disconnected successfully"}
