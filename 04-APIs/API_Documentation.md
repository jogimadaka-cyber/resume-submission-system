# REST API Documentation — Resume Submission System

**Base URL:** `http://localhost:5000/api`  
**Authentication:** Session-based Role Access (`candidate`, `recruiter`, `hiring_manager`, `admin`)

---

## Endpoints Summary

| Method | Endpoint | Access | Description |
|---|---|---|---|
| `GET` | `/api/health` | Public | API health check |
| `POST` | `/api/auth/register` | Public | Register a new candidate / user |
| `POST` | `/api/auth/login` | Public | Authenticate user and open session |
| `GET` | `/api/jobs` | Public | List active job openings |
| `POST` | `/api/jobs` | Recruiter / Admin | Create a new job opening |
| `POST` | `/api/resumes/upload` | Candidate | Upload or replace PDF/DOCX resume |
| `POST` | `/api/resumes/match-score` | Public / Internal | Calculate skill match score percentage |
| `GET` | `/api/applications` | Candidate | View submitted applications & status |
| `PATCH` | `/api/applications/<id>/status` | Recruiter / Manager / Admin | Shortlist, approve, or reject application |
| `GET` | `/api/reports/recruitment` | Recruiter / Manager / Admin | Generate recruitment summary report |

---

## Example Requests

### 1. Calculate Skill Match Score (`POST /api/resumes/match-score`)

```bash
curl -X POST http://localhost:5000/api/resumes/match-score \
  -H "Content-Type: application/json" \
  -d '{
    "candidate_skills": ["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Bootstrap", "Git"],
    "required_skills": ["Python", "Flask", "MySQL", "HTML", "CSS", "JavaScript", "Bootstrap", "Git", "REST API", "Testing"]
  }'
```

**Response (`200 OK`):**
```json
{
  "required_count": 10,
  "matched_count": 8,
  "missing_count": 2,
  "matched_skills": ["python", "flask", "mysql", "html", "css", "javascript", "bootstrap", "git"],
  "missing_skills": ["rest api", "testing"],
  "match_percentage": 80.0,
  "recommended_status": "Shortlisted"
}
```

### 2. Upload Resume (`POST /api/resumes/upload`)

```bash
curl -X POST http://localhost:5000/api/resumes/upload \
  -b cookies.txt \
  -F "job_id=1" \
  -F "skills=Python,Flask,MySQL,Git" \
  -F "resume=@candidate_resume.pdf"
```

### 3. Update Application Status (`PATCH /api/applications/1/status`)

```bash
curl -X PATCH http://localhost:5000/api/applications/1/status \
  -b cookies.txt \
  -H "Content-Type: application/json" \
  -d '{"status": "Shortlisted"}'
```
