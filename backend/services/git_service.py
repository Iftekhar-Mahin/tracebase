import os
import git
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from backend.models.models import Project, Commit, File, CommitFileLink

def verify_git_repository(path: str) -> bool:
    """Checks if a directory path is a valid git repository."""
    try:
        if not os.path.exists(path):
            return False
        git.Repo(path)
        return True
    except Exception:
        return False

def get_repo(path: str) -> git.Repo:
    try:
        return git.Repo(path)
    except Exception as e:
        raise ValueError(f"Invalid git repository path: {path}")

def index_repository(db: Session, project: Project):
    """
    Indexes the entire commit history of a local git repository incrementally.
    """
    if project.is_indexing:
        return
        
    repo = get_repo(project.path)
    project.is_indexing = True
    db.commit()
    
    try:
        # Fetch active commits
        try:
            commits_iter = list(repo.iter_commits())
        except Exception:
            commits_iter = []
            
        # Load existing commit hashes to avoid duplicates
        existing_commits = {
            c[0] for c in db.query(Commit.hexsha).filter(Commit.project_id == project.id).all()
        }
        
        # Load existing files map
        files_list = db.query(File).filter(File.project_id == project.id).all()
        existing_files = {f.path: f for f in files_list}
        
        # Index in chronological order (oldest to newest)
        for commit_obj in reversed(commits_iter):
            if commit_obj.hexsha in existing_commits:
                continue
                
            # Localize authored datetime
            authored_dt = datetime.fromtimestamp(commit_obj.authored_date, tz=timezone.utc).replace(tzinfo=None)
            
            insertions = 0
            deletions = 0
            files_changed = 0
            
            try:
                stats = commit_obj.stats
                insertions = stats.total.get('insertions', 0)
                deletions = stats.total.get('deletions', 0)
                files_changed = stats.total.get('files', 0)
            except Exception:
                pass
                
            db_commit = Commit(
                project_id=project.id,
                hexsha=commit_obj.hexsha,
                author_name=commit_obj.author.name or "Unknown",
                author_email=commit_obj.author.email or "unknown@example.com",
                authored_datetime=authored_dt,
                message=commit_obj.message,
                summary=commit_obj.summary or commit_obj.message.split('\n')[0][:100],
                insertions=insertions,
                deletions=deletions,
                files_changed_count=files_changed
            )
            db.add(db_commit)
            db.flush() # Yields commit ID
            
            # File differences
            parents = commit_obj.parents
            if parents:
                diffs = parents[0].diff(commit_obj)
            else:
                diffs = commit_obj.diff(git.NULL_TREE)
                
            for diff in diffs:
                file_path = diff.b_path or diff.a_path
                if not file_path:
                    continue
                    
                file_path = file_path.replace('\\', '/')
                
                # Check Git change type
                change_type_map = {
                    'A': 'ADDED',
                    'D': 'DELETED',
                    'M': 'MODIFIED',
                    'R': 'RENAMED',
                    'T': 'MODIFIED'
                }
                change_type = change_type_map.get(diff.change_type, 'MODIFIED')
                
                db_file = existing_files.get(file_path)
                if not db_file:
                    ext = os.path.splitext(file_path)[1]
                    db_file = File(
                        project_id=project.id,
                        path=file_path,
                        extension=ext,
                        hotspot_score=0.0
                    )
                    db.add(db_file)
                    db.flush()
                    existing_files[file_path] = db_file
                    
                db_file.last_modified_at = authored_dt
                db_file.hotspot_score += 1.0 # Bump edit frequency
                
                link = CommitFileLink(
                    commit_id=db_commit.id,
                    file_id=db_file.id,
                    change_type=change_type,
                    insertions=0, # Detail lines can be derived if needed
                    deletions=0
                )
                db.add(link)
                
            db.commit()
            
        project.last_indexed_at = datetime.utcnow()
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    finally:
        project.is_indexing = False
        db.commit()
