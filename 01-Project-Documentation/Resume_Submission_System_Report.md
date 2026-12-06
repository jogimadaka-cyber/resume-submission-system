# RESUME SUBMISSION SYSTEM

**An Activity Based Learning Project Prototype Report**  
Submitted in partial fulfilment of the requirements for the award of  
**BACHELOR OF TECHNOLOGY** in **COMPUTER SCIENCE AND ENGINEERING**

**By:**
- KONDA MUKESH REDDY — `2025DICBT10107`
- MIRIYALA CEPHAS PAUL — `2025DICBT10143`
- MADAKA JOGISWAR — `2025DICBT10127`
- KETHAVATU DURGA SRAVANESH NAYAK — `2025DICBT10101`
- NANDIPATI MUKESH SAI — `2025DICBT10150`

**Under The Supervision of:**  
Mr. B. Avinash, M.Tech (Ph.D), Assistant Professor

**Department of Computer Science and Engineering**  
**Vasireddy Venkatadri International Technological University (VVITU)**  
Nambur (V), Pedakakani (M), Guntur – 522 508  
Academic Year: 2026–27

---

## CERTIFICATE

This is to certify that the project report titled **"RESUME SUBMISSION SYSTEM"** is being submitted by **KONDA MUKESH REDDY** (Regd. No. `2025DICBT10107`), **MIRIYALA CEPHAS PAUL** (Regd. No. `2025DICBT10143`), **MADAKA JOGISWAR** (Regd. No. `2025DICBT10127`), **KETHAVATU DURGA SRAVANESH NAYAK** (Regd. No. `2025DICBT10101`), and **NANDIPATI MUKESH SAI** (Regd. No. `2025DICBT10150`) in II B.Tech I Semester, CSE (Cyber Security, IoT including Blockchain) is a record of bonafide work carried out by them.

**Course Instructor**  
*(Software Engineering Laboratory)*

---

## CONTENTS OUTLINE

1. **Communication**
   - 1.1 Problem Statement
   - 1.2 Stakeholders
   - 1.3 Requirements Gathering
   - 1.4 Proposed Solution
   - 1.5 Communication Deliverables
2. **Planning**
   - 2.1 Project Objectives
   - 2.2 Project Scope
   - 2.3 Technology Selection
   - 2.4 Project Schedule
   - 2.5 Risk Management
3. **Modeling**
   - 3.1 Use Case Model
4. **Construction**
   - 4.1 Development Modules
   - 4.2 Resume Submission Process
   - 4.3 Resume Match Score Calculation
5. **Testing**
   - 5.1 Sample Test Cases
6. **Deployment**
   - 6.1 Deployment Steps
   - 6.2 Final Outcome

---

## 1. Communication

Communication is the first phase where the development team communicates with stakeholders and understands their problems and requirements.

### 1.1 Problem Statement

In the traditional resume submission process, candidates submit resumes manually through emails, printed copies, or spreadsheets. This process is time-consuming and may result in lost applications, duplicate entries, delayed screening, and difficulty in tracking application status.

The proposed **Resume Submission System** will automate resume uploading, candidate profiling, screening, status tracking, and reporting.

### 1.2 Stakeholders

- Job Applicants / Candidates
- Recruiters / HR Managers
- Hiring Managers
- Department Heads / Placement Coordinators
- System Administrator

### 1.3 Requirements Gathering

The team discusses the following requirements with stakeholders:

**Candidate Requirements**
- Candidate registration and login
- View available job openings
- Upload resume (PDF/DOCX) and profile details
- Submit application for a selected job role
- Update or replace uploaded resume
- Track application and screening status

**Recruiter Requirements**
- Recruiter login
- View and download submitted resumes
- Filter and shortlist candidates by skills
- Update application status and generate reports

**Administrator Requirements**
- Manage candidates
- Manage recruiters
- Manage job postings and departments
- Manage resume records and categories
- Generate recruitment reports

### 1.4 Proposed Solution

A web-based system will be developed to manage resume submissions digitally:

```text
Candidate
   ↓
Login
   ↓
Select Job Opening
   ↓
Upload Resume & Details
   ↓
Submit Application
   ↓
Recruiter Reviews Resume
   ↓
Update Status & Shortlist
   ↓
Candidate Views Status
```

### 1.5 Communication Deliverables

- Problem Definition
- Stakeholder Identification
- Requirement List
- Initial Scope
- Feasibility Study
- Project Proposal

---

## 2. Planning

The planning phase determines how, when, and with what resources the project will be developed.

### 2.1 Project Objectives

- Automate resume submission and storage.
- Reduce manual screening and sorting errors.
- Calculate candidate skill match scores automatically.
- Allow candidates to monitor application status.
- Generate recruitment and shortlisting reports.
- Provide secure role-based access.

### 2.2 Project Scope

**Included**
- Candidate management
- Recruiter management
- Job posting management
- Resume upload and validation
- Resume screening and shortlisting
- Skill match calculation
- Application status tracking and reports
- Login and authentication

**Not Included in Initial Version**
- Automated video interviewing
- Background verification integration
- Payroll and onboarding management
- Third-party job board auto-sync

*(These can be added in future versions.)*

### 2.3 Technology Selection

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| UI Framework | Bootstrap |
| Backend | Python Django / Flask |
| Database | MySQL |
| Development Tool | VS Code |
| Testing | Selenium / Postman |
| Version Control | Git / GitHub |
| Deployment | Cloud Server |

### 2.4 Project Schedule

| Activity | Duration |
|---|---|
| Communication & Requirements | 1 Week |
| Planning | 1 Week |
| Modeling & Design | 1 Week |
| Construction | 3 Weeks |
| Testing | 1 Week |
| Deployment | 1 Week |
| **Total** | **8 Weeks** |

### 2.5 Risk Management

| Risk | Impact | Mitigation |
|---|---|---|
| Resume file corruption / data loss | High | File validation and regular database backup |
| Unauthorized access | High | Authentication and role-based access |
| Duplicate or invalid submissions | Medium | Format checks and duplicate detection |
| Server failure | High | Backup server / cloud deployment |
| Requirement changes | Medium | Flexible system design |

---

## 3. Modeling

The modeling phase converts requirements into system designs and UML models.

### 3.1 Use Case Model

**Actors**
- Candidate
- Recruiter
- Hiring Manager / Placement Coordinator
- Administrator

**Main Use Cases**

| Actor | Use Cases |
|---|---|
| Candidate | Login, Update Profile, Upload Resume, View Jobs, Track Status |
| Recruiter | Login, Post Job Opening, View Resumes, Filter Resumes, Shortlist Candidate, Generate Reports |
| Hiring Manager / Placement Coordinator | Login, Update Profile, Verify Eligibility, Review Shortlisted Resumes, Approve / Reject, Generate Reports |
| Administrator | Manage Users (Candidates & Recruiters), Configure File Rules, Manage Job Postings, System Backup, Manage Reports |

**Figure 3.1: UML Use Case Diagram — Resume Submission System**

```text
+-------------------------------------------------------------------+
|                     Resume Submission System                      |
|                                                                   |
|  Candidate  ---> (Login), (Update Profile), (Upload Resume),      |
|                  (Track Status)                                   |
|  Placement  ---> (Update Profile), (Verify Eligibility),          |
|  Coordinator     (Generate Reports)                               |
|  Recruiter  ---> (Login), (Post Job Opening), (Filter Resumes),   |
|                  (Shortlist Candidate)                            |
|  Admin      ---> (Post Job Opening), (Manage Users),              |
|                  (Configure File Rules), (System Backup)          |
+-------------------------------------------------------------------+
```

---

## 4. Construction

Construction includes coding, database implementation, integration, and testing.

### 4.1 Development Modules

```text
Resume Submission System
│
├── Login & Authentication
├── Candidate Management
├── Recruiter Management
├── Job Posting Management
├── Resume Upload & Validation
├── Resume Screening & Shortlisting
├── Skill Match Calculation
└── Report Generation
```

### 4.2 Resume Submission Process

```text
Candidate Login
   ↓
Candidate Dashboard
   ↓
Browse Job Openings
   ↓
Select Job Position
   ↓
Fill Profile Details
   ↓
Upload Resume (PDF/DOCX)
   ↓
Validate File & Details
   ↓
Submit Application
   ↓
Store Resume in Database
```

### 4.3 Resume Match Score Calculation

The system calculates:

$$\text{Match Percentage} = \frac{\text{Matched Skills}}{\text{Total Required Skills}} \times 100$$

**Example Output:**
- **Candidate:** ABC
- **Job Role:** Software Engineer
- **Required Skills:** 10
- **Matched Skills:** 8
- **Missing Skills:** 2
- **Match Score:** 80%
- **Status:** Shortlisted

---

## 5. Testing

### 5.1 Sample Test Cases

| Test ID | Test Case | Expected Result |
|---|---|---|
| TC01 | Enter valid username/password | Login successful |
| TC02 | Enter invalid password | Error message |
| TC03 | Register candidate | Candidate added |
| TC04 | Select job opening | Job details displayed |
| TC05 | Upload valid resume (PDF/DOCX) | Resume uploaded and saved |
| TC06 | Update uploaded resume | Resume record updated |
| TC07 | Calculate skill match score | Correct percentage displayed |
| TC08 | Generate recruitment report | Report displayed |
| TC09 | Candidate views application status | Correct status displayed |
| TC10 | Unauthorized user accesses page | Access denied |

---

## 6. Deployment

Deployment makes the completed system available to actual users.

### 6.1 Deployment Steps

1. Complete application development.
2. Complete system testing.
3. Create the production database.
4. Configure the web/application server.
5. Upload the application.
6. Connect the application to the database.
7. Configure user authentication.
8. Configure administrator account.
9. Add job postings, recruiters, departments, and candidate categories.
10. Enable HTTPS and appropriate access controls.
11. Perform final acceptance testing.
12. Train recruiters, hiring managers, and administrators.
13. Launch the system.
14. Monitor system performance.
15. Schedule regular database backups.

### 6.2 Final Outcome

The Resume Submission System provides an end-to-end software solution in which:

**Communication** identifies stakeholder needs → **Planning** defines scope, resources, schedule, and risks → **Modeling** creates UML, database, and system designs → **Construction** develops and tests the application → **Deployment** installs and releases the system for candidates, recruiters, hiring managers, and administrators.
