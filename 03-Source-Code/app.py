"""Main Flask application for the Resume Submission System."""

from functools import wraps
import os
import sys

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename

from config import Config
from models import ResumeRepository
from utils.resume_parser import save_resume_bytes

# Register REST API blueprint from 04-APIs
API_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "04-APIs"))
if API_DIR not in sys.path:
    sys.path.insert(0, API_DIR)
from api_routes import create_api_blueprint  # noqa: E402


def create_app(db_path: str = Config.SQLITE_PATH) -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)
    repo = ResumeRepository(db_path=db_path)

    def login_required(roles=None):
        def decorator(fn):
            @wraps(fn)
            def wrapper(*args, **kwargs):
                user = session.get("user")
                if not user:
                    return redirect(url_for("login_page"))
                if roles and user.get("role") not in roles:
                    return jsonify({"error": "Access denied"}), 403
                return fn(*args, **kwargs)
            return wrapper
        return decorator

    @app.route("/")
    def index():
        jobs = repo.list_jobs()
        return render_template("index.html", jobs=jobs, user=session.get("user"))

    @app.route("/login", methods=["GET", "POST"])
    def login_page():
        if request.method == "POST":
            email = request.form.get("email", "")
            password = request.form.get("password", "")
            user = repo.authenticate_user(email, password)
            if not user:
                return render_template("login.html", error="Invalid email or password."), 401
            session["user"] = user
            if user["role"] == "candidate":
                return redirect(url_for("candidate_dashboard"))
            return redirect(url_for("recruiter_dashboard"))
        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        return redirect(url_for("index"))

    @app.route("/candidate/dashboard", methods=["GET", "POST"])
    @login_required(roles={"candidate"})
    def candidate_dashboard():
        user = session["user"]
        message = None
        error = None
        if request.method == "POST":
            job_id = int(request.form.get("job_id", 0))
            skills = [s.strip() for s in request.form.get("skills", "").split(",") if s.strip()]
            uploaded = request.files.get("resume")
            if not uploaded or not uploaded.filename:
                error = "Please select a PDF or DOCX resume file."
            else:
                safe_name = secure_filename(uploaded.filename)
                raw_bytes = uploaded.read()
                try:
                    saved_path = save_resume_bytes(app.config["UPLOAD_FOLDER"], safe_name, raw_bytes)
                    repo.submit_or_update_resume(
                        candidate_id=user["id"],
                        job_id=job_id,
                        file_name=safe_name,
                        file_bytes=raw_bytes,
                        candidate_skills=skills,
                        file_path=saved_path,
                    )
                    message = "Resume uploaded and application submitted successfully."
                except ValueError as exc:
                    error = str(exc)

        jobs = repo.list_jobs()
        applications = repo.get_candidate_applications(user["id"])
        return render_template(
            "candidate_dashboard.html",
            user=user,
            jobs=jobs,
            applications=applications,
            message=message,
            error=error,
        )

    @app.route("/recruiter/dashboard")
    @login_required(roles={"recruiter", "hiring_manager", "admin"})
    def recruiter_dashboard():
        user = session["user"]
        report = repo.generate_recruitment_report(actor_role=user["role"])
        jobs = repo.list_jobs(active_only=False)
        return render_template("recruiter_dashboard.html", user=user, report=report, jobs=jobs)

    app.register_blueprint(create_api_blueprint(repo), url_prefix="/api")
    return app


if __name__ == "__main__":
    application = create_app()
    application.run(debug=True, port=5000)
