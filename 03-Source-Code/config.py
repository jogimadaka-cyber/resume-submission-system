"""Configuration settings for the Resume Submission System."""

import os


class Config:
    """Application configuration loaded from environment variables."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER", os.path.join("uploads", "resumes"))
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB limit
    ALLOWED_EXTENSIONS = {"pdf", "docx"}

    # MySQL configuration (production) or SQLite fallback (local dev/tests)
    DB_BACKEND = os.environ.get("DB_BACKEND", "sqlite")
    SQLITE_PATH = os.environ.get("SQLITE_PATH", "resume_system.db")
    MYSQL_HOST = os.environ.get("MYSQL_HOST", "localhost")
    MYSQL_PORT = int(os.environ.get("MYSQL_PORT", "3306"))
    MYSQL_USER = os.environ.get("MYSQL_USER", "root")
    MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "")
    MYSQL_DATABASE = os.environ.get("MYSQL_DATABASE", "resume_submission_db")
