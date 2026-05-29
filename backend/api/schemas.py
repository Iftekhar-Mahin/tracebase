from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Dict

class ProjectCreate(BaseModel):
    path: str
    name: Optional[str] = None

class ProjectResponse(BaseModel):
    id: int
    name: str
    path: str
    created_at: datetime
    last_indexed_at: Optional[datetime] = None
    is_indexing: bool

    class Config:
        from_attributes = True

class CommitResponse(BaseModel):
    id: int
    hexsha: str
    author_name: str
    author_email: str
    authored_datetime: datetime
    message: str
    summary: Optional[str] = None
    insertions: int
    deletions: int
    files_changed_count: int

    class Config:
        from_attributes = True

class FileResponse(BaseModel):
    id: int
    path: str
    extension: Optional[str] = None
    hotspot_score: float
    last_modified_at: datetime

    class Config:
        from_attributes = True

class DashboardStats(BaseModel):
    project_name: str
    total_commits: int
    total_files: int
    total_contributors: int
    hotspots: List[FileResponse]
    activity_by_date: Dict[str, int] # e.g. {"2026-05-28": 5}
    recent_commits: List[CommitResponse]

class MemoryNoteCreate(BaseModel):
    project_id: int
    file_id: Optional[int] = None
    content: str

class MemoryNoteResponse(BaseModel):
    id: int
    project_id: int
    file_id: Optional[int] = None
    content: str
    created_at: datetime

    class Config:
        from_attributes = True

class SearchResultChunk(BaseModel):
    id: int
    file_path: str
    chunk_index: int
    content: str
    similarity_score: float

class SearchResponse(BaseModel):
    query: str
    results: List[SearchResultChunk]

