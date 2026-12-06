"""Database access layer and core service logic for the Resume Submission System."""

import hashlib
import hmac
import os
import sqlite3
from typing import Any, Dict, List, Optional

from utils.resume_parser import compute_file_hash, validate_resume_file
from utils.skill_matcher import calculate_skill_match


def hash_password(password: str, salt: Optional[str] = None) -> str:
    """Hash a plaintext password with PBKDF2-HMAC-SHA256."""
    actual_salt = salt or os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), actual_salt.encode("utf-8"), 100_000).hex()
    return f"{actual_salt}${digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored PBKDF2 hash."""
    if "$" not in stored_hash:
        return False
    salt, expected = stored_hash.split("$", 1)
    candidate = hash_password(password, salt=salt).split("$", 1)[1]
    return hmac.compare_digest(candidate, expected)


class ResumeRepository:
    """Relational repository supporting SQLite (local/test) with MySQL-compatible schema."""

    VALID_ROLES = {"candidate", "recruiter", "hiring_manager", "admin"}
    VALID_STATUSES = {"Submitted", "Under Review", "Shortlisted", "Approved", "Rejected"}

    def __init__(self, db_path: str = "resume_system.db"):
        self.db_path = db_path
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _init_schema(self) -> None:
        conn = self._connect()
        try:
            with conn:
                conn.executescript(
                    """
                    CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        full_name TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE,
                        password_hash TEXT NOT NULL,
                        role TEXT NOT NULL DEFAULT 'candidate',
                        department TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    );
                    CREATE TABLE IF NOT EXISTS job_openings (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        department TEXT NOT NULL,
                        description TEXT NOT NULL,
                        required_skills TEXT NOT NULL,
                        posted_by INTEGER NOT NULL,
                        is_active INTEGER NOT NULL DEFAULT 1,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        FOREIGN KEY (posted_by) REFERENCES users(id) ON DELETE CASCADE
                    );
                    CREATE TABLE IF NOT EXISTS resumes (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        candidate_id INTEGER NOT NULL,
                        job_id INTEGER NOT NULL,
                        file_name TEXT NOT NULL,
                        file_path TEXT NOT NULL,
                        file_hash TEXT NOT NULL,
                        extracted_skills TEXT NOT NULL,
                        match_percentage REAL NOT NULL DEFAULT 0.0,
                        matched_count INTEGER NOT NULL DEFAULT 0,
                        missing_count INTEGER NOT NULL DEFAULT 0,
                        status TEXT NOT NULL DEFAULT 'Submitted',
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        UNIQUE(candidate_id, job_id),
                        FOREIGN KEY (candidate_id) REFERENCES users(id) ON DELETE CASCADE,
                        FOREIGN KEY (job_id) REFERENCES job_openings(id) ON DELETE CASCADE
                    );
                    """
                )
        finally:
            conn.close()

    def register_user(self, full_name: str, email: str, password: str, role: str = "candidate", department: str = "") -> Dict[str, Any]:
        if role not in self.VALID_ROLES:
            raise ValueError(f"Invalid role '{role}'.")
        pw_hash = hash_password(password)
        conn = self._connect()
        try:
            with conn:
                cur = conn.execute(
                    "INSERT INTO users (full_name, email, password_hash, role, department) VALUES (?, ?, ?, ?, ?)",
                    (full_name.strip(), email.strip().lower(), pw_hash, role, department.strip()),
                )
                user_id = cur.lastrowid
        finally:
            conn.close()
        return self.get_user_by_id(user_id)

    def authenticate_user(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        conn = self._connect()
        try:
            row = conn.execute("SELECT * FROM users WHERE email = ?", (email.strip().lower(),)).fetchone()
            if row and verify_password(password, row["password_hash"]):
                user = dict(row)
                user.pop("password_hash", None)
                return user
            return None
        finally:
            conn.close()

    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT id, full_name, email, role, department, created_at FROM users WHERE id = ?",
                (user_id,),
            ).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    def create_job(self, title: str, department: str, description: str, required_skills: List[str], posted_by: int) -> Dict[str, Any]:
        skills_csv = ", ".join(s.strip() for s in required_skills if s.strip())
        conn = self._connect()
        try:
            with conn:
                cur = conn.execute(
                    "INSERT INTO job_openings (title, department, description, required_skills, posted_by) VALUES (?, ?, ?, ?, ?)",
                    (title.strip(), department.strip(), description.strip(), skills_csv, posted_by),
                )
                job_id = cur.lastrowid
        finally:
            conn.close()
        return self.get_job(job_id)

    def list_jobs(self, active_only: bool = True) -> List[Dict[str, Any]]:
        query = "SELECT * FROM job_openings" + (" WHERE is_active = 1" if active_only else "") + " ORDER BY id DESC"
        conn = self._connect()
        try:
            return [dict(r) for r in conn.execute(query).fetchall()]
        finally:
            conn.close()

    def get_job(self, job_id: int) -> Optional[Dict[str, Any]]:
        conn = self._connect()
        try:
            row = conn.execute("SELECT * FROM job_openings WHERE id = ?", (job_id,)).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    def submit_or_update_resume(
        self,
        candidate_id: int,
        job_id: int,
        file_name: str,
        file_bytes: bytes,
        candidate_skills: List[str],
        file_path: str = "",
    ) -> Dict[str, Any]:
        valid, msg = validate_resume_file(file_name, file_bytes)
        if not valid:
            raise ValueError(msg)

        job = self.get_job(job_id)
        if not job:
            raise ValueError(f"Job opening {job_id} not found.")

        req_skills = [s.strip() for s in job["required_skills"].split(",") if s.strip()]
        match = calculate_skill_match(candidate_skills, req_skills)
        file_hash = compute_file_hash(file_bytes)
        skills_csv = ", ".join(candidate_skills)

        conn = self._connect()
        try:
            with conn:
                existing = conn.execute(
                    "SELECT id FROM resumes WHERE candidate_id = ? AND job_id = ?",
                    (candidate_id, job_id),
                ).fetchone()
                if existing:
                    conn.execute(
                        """
                        UPDATE resumes
                        SET file_name = ?, file_path = ?, file_hash = ?, extracted_skills = ?,
                            match_percentage = ?, matched_count = ?, missing_count = ?, status = ?,
                            updated_at = CURRENT_TIMESTAMP
                        WHERE id = ?
                        """,
                        (
                            file_name,
                            file_path or f"uploads/{file_name}",
                            file_hash,
                            skills_csv,
                            match["match_percentage"],
                            match["matched_count"],
                            match["missing_count"],
                            match["recommended_status"],
                            existing["id"],
                        ),
                    )
                    resume_id = existing["id"]
                else:
                    cur = conn.execute(
                        """
                        INSERT INTO resumes (
                            candidate_id, job_id, file_name, file_path, file_hash,
                            extracted_skills, match_percentage, matched_count, missing_count, status
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            candidate_id,
                            job_id,
                            file_name,
                            file_path or f"uploads/{file_name}",
                            file_hash,
                            skills_csv,
                            match["match_percentage"],
                            match["matched_count"],
                            match["missing_count"],
                            match["recommended_status"],
                        ),
                    )
                    resume_id = cur.lastrowid

                row = conn.execute("SELECT * FROM resumes WHERE id = ?", (resume_id,)).fetchone()
                return dict(row)
        finally:
            conn.close()

    def update_application_status(self, resume_id: int, new_status: str, actor_role: str) -> Dict[str, Any]:
        if actor_role not in {"recruiter", "hiring_manager", "admin"}:
            raise PermissionError("Unauthorized role to update application status.")
        if new_status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid status '{new_status}'.")
        conn = self._connect()
        try:
            with conn:
                conn.execute(
                    "UPDATE resumes SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                    (new_status, resume_id),
                )
                row = conn.execute("SELECT * FROM resumes WHERE id = ?", (resume_id,)).fetchone()
                if not row:
                    raise ValueError(f"Application {resume_id} not found.")
                return dict(row)
        finally:
            conn.close()

    def get_candidate_applications(self, candidate_id: int) -> List[Dict[str, Any]]:
        conn = self._connect()
        try:
            rows = conn.execute(
                """
                SELECT r.*, j.title AS job_title, j.department
                FROM resumes r
                JOIN job_openings j ON j.id = r.job_id
                WHERE r.candidate_id = ?
                ORDER BY r.updated_at DESC
                """,
                (candidate_id,),
            ).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def generate_recruitment_report(self, actor_role: str) -> Dict[str, Any]:
        if actor_role not in {"recruiter", "hiring_manager", "admin"}:
            raise PermissionError("Access denied: insufficient role privileges.")
        conn = self._connect()
        try:
            total = conn.execute("SELECT COUNT(*) FROM resumes").fetchone()[0]
            shortlisted = conn.execute("SELECT COUNT(*) FROM resumes WHERE status = 'Shortlisted'").fetchone()[0]
            approved = conn.execute("SELECT COUNT(*) FROM resumes WHERE status = 'Approved'").fetchone()[0]
            avg_score_row = conn.execute("SELECT AVG(match_percentage) FROM resumes").fetchone()[0]
            return {
                "total_applications": total,
                "shortlisted_count": shortlisted,
                "approved_count": approved,
                "average_match_percentage": round(avg_score_row or 0.0, 2),
            }
        finally:
            conn.close()
