from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.models import Project, File, MemoryNote
from backend.api.schemas import MemoryNoteCreate, MemoryNoteResponse

router = APIRouter(prefix="/notes", tags=["notes"])

@router.post("/", response_model=MemoryNoteResponse)
def create_note(note_data: MemoryNoteCreate, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == note_data.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    if note_data.file_id:
        file = db.query(File).filter(File.id == note_data.file_id).first()
        if not file or file.project_id != project.id:
            raise HTTPException(status_code=400, detail="Invalid file ID for this project")
            
    db_note = MemoryNote(
        project_id=note_data.project_id,
        file_id=note_data.file_id,
        content=note_data.content
    )
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    
    return db_note

@router.get("/{project_id}", response_model=List[MemoryNoteResponse])
def get_notes(project_id: int, file_id: int = None, db: Session = Depends(get_db)):
    query = db.query(MemoryNote).filter(MemoryNote.project_id == project_id)
    if file_id:
        query = query.filter(MemoryNote.file_id == file_id)
        
    return query.order_by(MemoryNote.created_at.desc()).all()
