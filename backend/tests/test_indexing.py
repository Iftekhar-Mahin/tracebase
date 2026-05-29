import os
import sys

# Add project root to python path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from sqlalchemy.orm import Session
from backend.database import SessionLocal, engine, Base
from backend.models.models import Project, Commit, File, CommitFileLink
from backend.services.git_service import verify_git_repository, index_repository

def main():
    print("=== Tracebase Indexing Test CLI ===")
    
    # Auto create tables
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        # We can index Tracebase's parent folder (which is typically the git repo)
        # or the current directory. Let's check which is a valid git repository.
        target_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")).replace('\\', '/')
        
        # Walk up to find a git repository
        current_path = target_path
        git_repo_path = None
        for _ in range(3):
            if verify_git_repository(current_path):
                git_repo_path = current_path
                break
            current_path = os.path.dirname(current_path)
            
        if not git_repo_path:
            print("No valid local Git repository found in parent paths. Please specify one.")
            git_repo_path = input("Enter absolute path to a Git repository: ").replace('\\', '/')
            if not verify_git_repository(git_repo_path):
                print("Error: Invalid Git repository path!")
                sys.exit(1)
                
        print(f"Target repository identified: {git_repo_path}")
        
        # Check if already in db
        project = db.query(Project).filter(Project.path == git_repo_path).first()
        if not project:
            print("Creating new project record...")
            project = Project(
                name=os.path.basename(git_repo_path) or "test-repo",
                path=git_repo_path,
                is_indexing=False
            )
            db.add(project)
            db.commit()
            db.refresh(project)
            
        print(f"Starting indexing for project ID: {project.id} ({project.name})...")
        index_repository(db, project)
        print("Indexing completed successfully!")
        
        # Print results
        commits_count = db.query(Commit).filter(Commit.project_id == project.id).count()
        files_count = db.query(File).filter(File.project_id == project.id).count()
        links_count = db.query(CommitFileLink).join(Commit).filter(Commit.project_id == project.id).count()
        
        print("\n=== Repository Statistics ===")
        print(f"Total Commits: {commits_count}")
        print(f"Total Files Tracked: {files_count}")
        print(f"Total Commit-File Interactions: {links_count}")
        
        # Show top hotspots
        print("\n=== Top 5 Hotspot Files (Most changed) ===")
        hotspots = db.query(File).filter(File.project_id == project.id).order_by(File.hotspot_score.desc()).limit(5).all()
        for idx, file in enumerate(hotspots, 1):
            print(f"{idx}. {file.path} (score: {file.hotspot_score})")
            
    except Exception as e:
        print(f"\nAn error occurred during verification: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    main()
