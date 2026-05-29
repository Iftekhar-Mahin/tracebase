from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from collections import Counter
from backend.database import get_db
from backend.models.models import Project, Commit, File
from backend.api.schemas import DashboardStats, FileResponse, CommitResponse

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/{project_id}", response_model=DashboardStats)
def get_dashboard_stats(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    # Commit Count
    total_commits = db.query(Commit).filter(Commit.project_id == project_id).count()
    
    # File Count
    total_files = db.query(File).filter(File.project_id == project_id).count()
    
    # Contributors
    total_contributors = (
        db.query(Commit.author_email)
        .filter(Commit.project_id == project_id)
        .distinct()
        .count()
    )
    
    # Hotspots: top 5 files by hotspot_score
    hotspots = (
        db.query(File)
        .filter(File.project_id == project_id)
        .order_by(File.hotspot_score.desc())
        .limit(5)
        .all()
    )
    
    # Activity: Commit counts by date (ISO format)
    commit_dates = (
        db.query(Commit.authored_datetime)
        .filter(Commit.project_id == project_id)
        .all()
    )
    activity_counter = Counter(c[0].date().isoformat() for c in commit_dates if c[0])
    
    # Recent 10 Commits
    recent_commits = (
        db.query(Commit)
        .filter(Commit.project_id == project_id)
        .order_by(Commit.authored_datetime.desc())
        .limit(10)
        .all()
    )
    
    return DashboardStats(
        project_name=project.name,
        total_commits=total_commits,
        total_files=total_files,
        total_contributors=total_contributors,
        hotspots=hotspots,
        activity_by_date=dict(activity_counter),
        recent_commits=recent_commits
    )
