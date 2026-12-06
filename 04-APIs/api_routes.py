"""RESTful API Blueprint for the Resume Submission System."""

from flask import Blueprint, jsonify, request, session
from werkzeug.utils import secure_filename

from utils.skill_matcher import calculate_skill_match


def create_api_blueprint(repo) -> Blueprint:
    api = Blueprint("api", __name__)

    @api.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "service": "Resume Submission System API"}), 200

    @api.route("/auth/register", methods=["POST"])
    def register():
        data = request.get_json(silent=True) or {}
        required = ("full_name", "email", "password")
        if not all(data.get(field) for field in required):
            return jsonify({"error": "full_name, email, and password are required"}), 400
        try:
            user = repo.register_user(
                full_name=data["full_name"],
                email=data["email"],
                password=data["password"],
                role=data.get("role", "candidate"),
                department=data.get("department", ""),
            )
            return jsonify({"user": user}), 201
        except Exception as exc:
            return jsonify({"error": str(exc)}), 400

    @api.route("/auth/login", methods=["POST"])
    def login():
        data = request.get_json(silent=True) or {}
        user = repo.authenticate_user(data.get("email", ""), data.get("password", ""))
        if not user:
            return jsonify({"error": "Invalid credentials"}), 401
        session["user"] = user
        return jsonify({"message": "Login successful", "user": user}), 200

    @api.route("/jobs", methods=["GET"])
    def list_jobs():
        return jsonify({"jobs": repo.list_jobs()}), 200

    @api.route("/jobs", methods=["POST"])
    def create_job():
        user = session.get("user")
        if not user or user.get("role") not in {"recruiter", "admin"}:
            return jsonify({"error": "Unauthorized"}), 403
        data = request.get_json(silent=True) or {}
        job = repo.create_job(
            title=data.get("title", ""),
            department=data.get("department", ""),
            description=data.get("description", ""),
            required_skills=data.get("required_skills", []),
            posted_by=user["id"],
        )
        return jsonify({"job": job}), 201

    @api.route("/resumes/upload", methods=["POST"])
    def upload_resume():
        user = session.get("user")
        if not user:
            return jsonify({"error": "Authentication required"}), 401
        uploaded = request.files.get("resume")
        job_id = request.form.get("job_id", type=int)
        skills_raw = request.form.get("skills", "")
        if not uploaded or not job_id:
            return jsonify({"error": "resume file and job_id are required"}), 400

        skills = [s.strip() for s in skills_raw.split(",") if s.strip()]
        try:
            record = repo.submit_or_update_resume(
                candidate_id=user["id"],
                job_id=job_id,
                file_name=secure_filename(uploaded.filename),
                file_bytes=uploaded.read(),
                candidate_skills=skills,
            )
            return jsonify({"application": record}), 201
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400

    @api.route("/resumes/match-score", methods=["POST"])
    def compute_match_score():
        data = request.get_json(silent=True) or {}
        result = calculate_skill_match(
            candidate_skills=data.get("candidate_skills", []),
            required_skills=data.get("required_skills", []),
        )
        return jsonify(result), 200

    @api.route("/applications", methods=["GET"])
    def my_applications():
        user = session.get("user")
        if not user:
            return jsonify({"error": "Authentication required"}), 401
        return jsonify({"applications": repo.get_candidate_applications(user["id"])}), 200

    @api.route("/applications/<int:resume_id>/status", methods=["PATCH"])
    def update_status(resume_id: int):
        user = session.get("user")
        if not user:
            return jsonify({"error": "Authentication required"}), 401
        data = request.get_json(silent=True) or {}
        try:
            updated = repo.update_application_status(
                resume_id=resume_id,
                new_status=data.get("status", ""),
                actor_role=user["role"],
            )
            return jsonify({"application": updated}), 200
        except PermissionError as exc:
            return jsonify({"error": str(exc)}), 403
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400

    @api.route("/reports/recruitment", methods=["GET"])
    def recruitment_report():
        user = session.get("user")
        if not user:
            return jsonify({"error": "Authentication required"}), 401
        try:
            report = repo.generate_recruitment_report(actor_role=user["role"])
            return jsonify({"report": report}), 200
        except PermissionError as exc:
            return jsonify({"error": str(exc)}), 403

    return api
