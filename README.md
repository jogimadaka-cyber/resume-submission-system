# Resume Submission System

**Software Engineering — Project-Based Learning (PBL)**  
**Department of Computer Science and Engineering**  
**Vasireddy Venkatadri International Technological University (VVITU)**  
*Academic Year: 2026–27*

---

## Team Details

| S.No | Student Name | Registration No. |
|---|---|---|
| 1 | Konda Mukesh Reddy | `2025DICBT10107` |
| 2 | Miriyala Cephas Paul | `2025DICBT10143` |
| 3 | Madaka Jogiswar | `2025DICBT10127` |
| 4 | Kethavatu Durga Sravanesh Nayak | `2025DICBT10101` |
| 5 | Nandipati Mukesh Sai | `2025DICBT10150` |

**Class:** II B.Tech I Semester — CSE (Cyber Security, IoT including Blockchain)  
**Under the Supervision of:** Mr. B. Avinash, M.Tech (Ph.D), Assistant Professor  

---

## Project Overview

In the traditional resume submission process, candidates submit resumes manually through emails, printed copies, or spreadsheets, leading to lost applications, duplicate entries, delayed screening, and poor status visibility.

The **Resume Submission System** is a web-based platform designed to automate:
- Candidate registration, profile management, and PDF/DOCX resume uploads
- Job opening management and role-based workflows (Candidate, Recruiter, Hiring Manager, Administrator)
- Automated **Skill Match Score** calculation:
  $$\text{Match Percentage} = \frac{\text{Matched Skills}}{\text{Total Required Skills}} \times 100$$
- Candidate filtering, shortlisting, application status tracking, and recruitment reporting

---

## Repository Structure

```text
resume-submission-system/
├── README.md
├── 01-Project-Documentation/
│   ├── Resume_Submission_System_Report.pdf      # Complete PBL Report (Title, Certificate, Corrected Index & Chapters 1–6)
│   ├── Resume_Submission_System_Report.docx     # Editable Word format of the PBL Report
│   └── Resume_Submission_System_Report.md       # Markdown source of the PBL Report
├── 02-Project-Presentation/
│   ├── Resume_Submission_System_Presentation.pptx   # Project Presentation Slides (PowerPoint)
│   └── Resume_Submission_System_Presentation.pdf    # PDF export of Presentation Slides
├── 03-Source-Code/
│   ├── app.py                                   # Main Flask application entry point
│   ├── config.py                                # Application & MySQL database configuration
│   ├── models.py                                # Data models & database access layer
│   ├── schema.sql                               # MySQL relational database schema
│   ├── requirements.txt                         # Python dependencies
│   ├── utils/
│   │   ├── resume_parser.py                     # PDF/DOCX validation & duplicate detection
│   │   └── skill_matcher.py                     # Skill extraction & match percentage engine
│   ├── templates/                               # Bootstrap 5 HTML templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── candidate_dashboard.html
│   │   └── recruiter_dashboard.html
│   ├── static/
│   │   ├── css/style.css
│   │   └── js/app.js
│   └── tests/
│       └── test_system.py                       # Automated test suite covering TC01–TC10
└── 04-APIs/
    ├── api_routes.py                            # RESTful API Blueprint endpoints
    ├── API_Documentation.md                     # Endpoint specifications & cURL examples
    ├── openapi.yaml                             # OpenAPI 3.0 specification
    └── postman_collection.json                  # Postman collection for API testing
```

---

## Technology Stack

| Component | Technology |
|---|---|
| **Frontend** | HTML5, CSS3, JavaScript, Bootstrap 5 |
| **Backend** | Python (Flask) |
| **Database** | MySQL |
| **Testing** | Python `unittest`, Selenium, Postman |
| **Version Control** | Git & GitHub |
| **Deployment** | Cloud Server (HTTPS enabled) |

---

## Quick Start (Local Development)

1. **Install dependencies:**
   ```bash
   cd 03-Source-Code
   pip install -r requirements.txt
   ```
2. **Initialize database:**
   - Import `03-Source-Code/schema.sql` into MySQL, or configure `DATABASE_URL` in environment variables.
3. **Run the application:**
   ```bash
   python app.py
   ```
4. **Run unit tests (TC01–TC10):**
   ```bash
   python -m unittest discover -s 03-Source-Code/tests -v
   ```

---

## AI Tools Utilization

AI-assisted development tools were utilized during this PBL project to structure REST API blueprints, implement clean resume validation and skill-matching utilities, generate automated test cases mapped to the Software Engineering test plan (`TC01`–`TC10`), and prepare technical documentation and presentation materials.
