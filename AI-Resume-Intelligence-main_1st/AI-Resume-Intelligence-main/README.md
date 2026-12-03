# AI Resume Intelligence

AI Resume Intelligence is a Flask-based web application that analyzes resumes and evaluates how well they match a given job description.

The system provides resume scoring, ATS analysis, job matching, skill-gap analysis, resume strengths, improvement suggestions, job recommendations, candidate profiling, and downloadable PDF reports.

---

## 🚀 Features

### 1. Resume Analysis
- Upload a PDF resume
- Extract text from the resume
- Analyze resume quality
- Generate an overall resume score
- Provide a resume rating

### 2. Job Matching
- Enter a target job description
- Identify skills required for the job
- Compare resume skills with job requirements
- Calculate job match percentage
- Display matched and missing skills

### 3. ATS Analysis
- Analyze important keywords
- Compare resume keywords with job requirements
- Generate an ATS score
- Identify missing keywords

### 4. Skill Gap Analysis
- Identify skills already present in the resume
- Identify missing skills required for the job
- Provide recommendations for improving the skill set

### 5. Resume Strengths
The system identifies strong areas of the resume and provides positive feedback.

### 6. Resume Improvement
The system provides suggestions to improve the resume based on the analysis.

### 7. Job Recommendations
The system recommends suitable job roles based on the candidate's detected skills and profile.

### 8. Candidate Profile
The application generates a candidate profile from the information extracted from the resume.

### 9. Resume Rating
The resume is categorized into:

| Score | Rating |
|---|---|
| 80–100 | Excellent Resume |
| 60–79 | Good Resume |
| 40–59 | Average Resume |
| 0–39 | Needs Improvement |

### 10. User Authentication
- User registration
- Secure password hashing
- User login
- Logout
- User-specific analysis history

### 11. Dashboard
The dashboard displays:
- Total analyses
- Average score
- Best score
- Previous resume analyses
- Analysis details
- Delete analysis option

### 12. PDF Report
Users can generate and download a PDF report containing the resume analysis results.

---

## 🧠 Scoring System

The application calculates the overall score using three major components:

- Resume Quality: 30%
- Job Match: 40%
- ATS Score: 30%

The calculation is:

```text
Overall Score =
(Resume Score × 0.30)
+ (Job Match Score × 0.40)
+ (ATS Score × 0.30)