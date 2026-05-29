from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Float, JSON

from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    path = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_indexed_at = Column(DateTime, nullable=True)
    is_indexing = Column(Boolean, default=False)

    commits = relationship("Commit", back_populates="project", cascade="all, delete-orphan")
    files = relationship("File", back_populates="project", cascade="all, delete-orphan")
    notes = relationship("MemoryNote", back_populates="project", cascade="all, delete-orphan")


class Commit(Base):
    __tablename__ = "commits"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    hexsha = Column(String(40), index=True, nullable=False)
    author_name = Column(String, nullable=False)
    author_email = Column(String, nullable=False)
    authored_datetime = Column(DateTime, nullable=False)
    message = Column(Text, nullable=False)
    summary = Column(String, nullable=True)
    insertions = Column(Integer, default=0)
    deletions = Column(Integer, default=0)
    files_changed_count = Column(Integer, default=0)

    project = relationship("Project", back_populates="commits")
    file_links = relationship("CommitFileLink", back_populates="commit", cascade="all, delete-orphan")


class File(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    path = Column(String, index=True, nullable=False)
    extension = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_modified_at = Column(DateTime, default=datetime.utcnow)
    hotspot_score = Column(Float, default=0.0) # Number of commits touching this file

    project = relationship("Project", back_populates="files")
    commit_links = relationship("CommitFileLink", back_populates="file", cascade="all, delete-orphan")
    chunks = relationship("FileChunk", back_populates="file", cascade="all, delete-orphan")
    notes = relationship("MemoryNote", back_populates="file", cascade="all, delete-orphan")


class CommitFileLink(Base):
    __tablename__ = "commit_file_links"

    id = Column(Integer, primary_key=True, index=True)
    commit_id = Column(Integer, ForeignKey("commits.id", ondelete="CASCADE"), nullable=False)
    file_id = Column(Integer, ForeignKey("files.id", ondelete="CASCADE"), nullable=False)
    change_type = Column(String, nullable=False) # ADDED, MODIFIED, DELETED, RENAMED
    insertions = Column(Integer, default=0)
    deletions = Column(Integer, default=0)
    patch = Column(Text, nullable=True)

    commit = relationship("Commit", back_populates="file_links")
    file = relationship("File", back_populates="commit_links")


class MemoryNote(Base):
    __tablename__ = "memory_notes"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    file_id = Column(Integer, ForeignKey("files.id", ondelete="CASCADE"), nullable=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="notes")
    file = relationship("File", back_populates="notes")


class FileChunk(Base):
    __tablename__ = "file_chunks"

    id = Column(Integer, primary_key=True, index=True)
    file_id = Column(Integer, ForeignKey("files.id", ondelete="CASCADE"), nullable=False)
    chunk_index = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)
    embedding = Column(JSON, nullable=True) # Fallback to store embedding vector as JSON list

    file = relationship("File", back_populates="chunks")
