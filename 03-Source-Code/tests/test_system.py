"""Automated test suite covering TC01–TC10 from the PBL Report."""

import os
import sys
import tempfile
import unittest

SRC_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from models import ResumeRepository  # noqa: E402
from utils.skill_matcher import calculate_skill_match  # noqa: E402


class ResumeSubmissionSystemTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.tmp.close()
        self.repo = ResumeRepository(db_path=self.tmp.name)
        self.recruiter = self.repo.register_user(
            "HR Recruiter", "recruiter@vvitu.ac.in", "Recruit@123", role="recruiter", department="Engineering"
        )
        self.candidate = self.repo.register_user(
            "Konda Mukesh Reddy", "mukesh@vvitu.ac.in", "Mukesh@123", role="candidate"
        )
        self.job = self.repo.create_job(
            title="Software Engineer",
            department="CSE",
            description="Backend & Web Engineer",
            required_skills=[
                "Python", "Flask", "MySQL", "HTML", "CSS",
                "JavaScript", "Bootstrap", "Git", "REST API", "Testing",
            ],
            posted_by=self.recruiter["id"],
        )

    def tearDown(self):
        if os.path.exists(self.tmp.name):
            os.remove(self.tmp.name)

    def test_tc01_valid_login(self):
        user = self.repo.authenticate_user("mukesh@vvitu.ac.in", "Mukesh@123")
        self.assertIsNotNone(user)
        self.assertEqual(user["role"], "candidate")

    def test_tc02_invalid_password(self):
        user = self.repo.authenticate_user("mukesh@vvitu.ac.in", "WrongPass")
        self.assertIsNone(user)

    def test_tc03_register_candidate(self):
        new_user = self.repo.register_user("Cephas Paul", "cephas@vvitu.ac.in", "Pass@123", role="candidate")
        self.assertEqual(new_user["full_name"], "Cephas Paul")
        self.assertEqual(new_user["role"], "candidate")

    def test_tc04_select_job_opening(self):
        jobs = self.repo.list_jobs()
        self.assertEqual(len(jobs), 1)
        self.assertEqual(jobs[0]["title"], "Software Engineer")

    def test_tc05_upload_valid_resume_pdf(self):
        res = self.repo.submit_or_update_resume(
            candidate_id=self.candidate["id"],
            job_id=self.job["id"],
            file_name="mukesh_resume.pdf",
            file_bytes=b"%PDF-1.4 sample resume content",
            candidate_skills=["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Git", "REST API"],
        )
        self.assertEqual(res["file_name"], "mukesh_resume.pdf")
        self.assertEqual(res["match_percentage"], 80.0)
        self.assertEqual(res["status"], "Shortlisted")

    def test_tc06_update_uploaded_resume(self):
        self.repo.submit_or_update_resume(
            candidate_id=self.candidate["id"],
            job_id=self.job["id"],
            file_name="v1.pdf",
            file_bytes=b"%PDF-1.4 v1",
            candidate_skills=["Python", "Flask"],
        )
        updated = self.repo.submit_or_update_resume(
            candidate_id=self.candidate["id"],
            job_id=self.job["id"],
            file_name="v2.docx",
            file_bytes=b"PK\x03\x04 updated docx",
            candidate_skills=["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Bootstrap", "Git"],
        )
        self.assertEqual(updated["file_name"], "v2.docx")
        self.assertEqual(updated["match_percentage"], 80.0)

    def test_tc07_calculate_skill_match_score(self):
        result = calculate_skill_match(
            candidate_skills=["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Bootstrap", "Git"],
            required_skills=["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Bootstrap", "Git", "REST API", "Testing"],
        )
        self.assertEqual(result["matched_count"], 8)
        self.assertEqual(result["missing_count"], 2)
        self.assertEqual(result["match_percentage"], 80.0)
        self.assertEqual(result["recommended_status"], "Shortlisted")

    def test_tc08_generate_recruitment_report(self):
        self.repo.submit_or_update_resume(
            candidate_id=self.candidate["id"],
            job_id=self.job["id"],
            file_name="resume.pdf",
            file_bytes=b"%PDF-1.4 content",
            candidate_skills=["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Bootstrap", "Git"],
        )
        report = self.repo.generate_recruitment_report(actor_role="recruiter")
        self.assertEqual(report["total_applications"], 1)
        self.assertEqual(report["shortlisted_count"], 1)
        self.assertEqual(report["average_match_percentage"], 80.0)

    def test_tc09_candidate_views_application_status(self):
        submitted = self.repo.submit_or_update_resume(
            candidate_id=self.candidate["id"],
            job_id=self.job["id"],
            file_name="resume.pdf",
            file_bytes=b"%PDF-1.4 content",
            candidate_skills=["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Bootstrap", "Git"],
        )
        self.repo.update_application_status(submitted["id"], "Approved", actor_role="hiring_manager")
        apps = self.repo.get_candidate_applications(self.candidate["id"])
        self.assertEqual(apps[0]["status"], "Approved")

    def test_tc10_unauthorized_user_access_denied(self):
        with self.assertRaises(PermissionError):
            self.repo.generate_recruitment_report(actor_role="candidate")


if __name__ == "__main__":
    unittest.main()
