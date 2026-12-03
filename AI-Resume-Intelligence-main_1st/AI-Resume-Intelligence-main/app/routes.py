import os
import json

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    send_from_directory
)

from werkzeug.utils import secure_filename

from app import db
from app.models.analysis import Analysis
from app.models.user import User

from app.services.pdf_extractor import extract_text_from_pdf
from app.services.skill_extractor import extract_skills, SKILLS
from app.services.resume_analyzer import analyze_resume
from app.services.job_matcher import calculate_job_match
from app.services.skill_gap import generate_skill_gap
from app.services.ats_analyzer import analyze_ats_keywords
from app.services.resume_strengths import generate_resume_strengths
from app.services.job_recommendations import generate_job_recommendations
from app.services.resume_improvement import generate_resume_improvements
from app.services.candidate_profile import generate_candidate_profile
from app.services.resume_rating import get_resume_rating
from app.services.pdf_report import generate_pdf_report


# ============================================================
# CREATE BLUEPRINT
# ============================================================

main = Blueprint(
    "main",
    __name__
)


# ============================================================
# UPLOAD FOLDER
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "uploads"
)


# ============================================================
# FILE SETTINGS
# ============================================================

MAX_FILE_SIZE = 5 * 1024 * 1024

ALLOWED_EXTENSION = ".pdf"


# ============================================================
# HOME PAGE
# ============================================================

@main.route("/")
def home():

    return render_template(
        "index.html"
    )


# ============================================================
# REGISTER
# ============================================================

@main.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        # ----------------------------------------------------
        # Validate fields
        # ----------------------------------------------------

        if not name or not email or not password:

            return "Please fill all fields."

        # ----------------------------------------------------
        # Check password confirmation
        # ----------------------------------------------------

        if password != confirm_password:

            return "Passwords do not match."

        # ----------------------------------------------------
        # Check existing user
        # ----------------------------------------------------

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:

            return (
                "An account with this email already exists."
            )

        # ----------------------------------------------------
        # Create user
        # ----------------------------------------------------

        user = User(
            name=name,
            email=email
        )

        user.set_password(
            password
        )

        # ----------------------------------------------------
        # Save user
        # ----------------------------------------------------

        db.session.add(
            user
        )

        db.session.commit()

        # ----------------------------------------------------
        # Go to login
        # ----------------------------------------------------

        return redirect(
            url_for(
                "main.login"
            )
        )

    return render_template(
        "register.html"
    )


# ============================================================
# LOGIN
# ============================================================

@main.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        # ----------------------------------------------------
        # Validate fields
        # ----------------------------------------------------

        if not email or not password:

            return (
                "Please enter email and password."
            )

        # ----------------------------------------------------
        # Find user
        # ----------------------------------------------------

        user = User.query.filter_by(
            email=email
        ).first()

        # ----------------------------------------------------
        # Check credentials
        # ----------------------------------------------------

        if user is None:

            return (
                "Invalid email or password."
            )

        if not user.check_password(
            password
        ):

            return (
                "Invalid email or password."
            )

        # ----------------------------------------------------
        # Create login session
        # ----------------------------------------------------

        session["user_id"] = user.id
        session["user_name"] = user.name

        # ----------------------------------------------------
        # Redirect to dashboard
        # ----------------------------------------------------

        return redirect(
            url_for(
                "main.dashboard"
            )
        )

    return render_template(
        "login.html"
    )


# ============================================================
# LOGOUT
# ============================================================

@main.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for(
            "main.login"
        )
    )


# ============================================================
# RESUME UPLOAD AND ANALYSIS
# ============================================================

@main.route(
    "/upload",
    methods=["POST"]
)
def upload_resume():

    # --------------------------------------------------------
    # 1. Check login
    # --------------------------------------------------------

    if "user_id" not in session:

        return redirect(
            url_for(
                "main.login"
            )
        )

    # --------------------------------------------------------
    # 2. Get uploaded resume
    # --------------------------------------------------------

    file = request.files.get(
        "resume"
    )

    if file is None:

        return "No resume file uploaded."

    if file.filename == "":

        return "Please select a resume PDF."

    # --------------------------------------------------------
    # 3. Check PDF extension
    # --------------------------------------------------------

    if not file.filename.lower().endswith(
        ALLOWED_EXTENSION
    ):

        return "Only PDF files are allowed."

    # --------------------------------------------------------
    # 4. Check file size
    # --------------------------------------------------------

    try:

        file.seek(
            0,
            os.SEEK_END
        )

        file_size = file.tell()

        file.seek(0)

    except Exception:

        return (
            "Unable to read the uploaded file."
        )

    if file_size > MAX_FILE_SIZE:

        return (
            "The uploaded file is too large. "
            "Please upload a PDF smaller than 5 MB."
        )

    # --------------------------------------------------------
    # 5. Get job description
    # --------------------------------------------------------

    job_description = request.form.get(
        "job_description",
        ""
    ).strip()

    if job_description == "":

        return "Please enter a job description."

    # --------------------------------------------------------
    # 6. Create uploads folder
    # --------------------------------------------------------

    os.makedirs(
        UPLOAD_FOLDER,
        exist_ok=True
    )

    # --------------------------------------------------------
    # 7. Secure filename
    # --------------------------------------------------------

    filename = secure_filename(
        file.filename
    )

    if not filename:

        return (
            "Invalid filename. "
            "Please choose another PDF."
        )

    # --------------------------------------------------------
    # 8. Save uploaded resume
    # --------------------------------------------------------

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    try:

        file.save(
            file_path
        )

    except Exception:

        return (
            "Unable to save the uploaded resume."
        )

    # ========================================================
    # 9. Extract text from PDF
    # ========================================================

    try:

        resume_text = extract_text_from_pdf(
            file_path
        )

    except Exception:

        return (
            "Unable to read this PDF. "
            "Please upload a valid and readable PDF."
        )

    # --------------------------------------------------------
    # Check extracted text
    # --------------------------------------------------------

    if not resume_text or not resume_text.strip():

        return (
            "No readable text was found in this PDF. "
            "Please upload a text-based resume PDF."
        )

    # ========================================================
    # 10. Detect skills
    # ========================================================

    detected_skills = extract_skills(
        resume_text
    )

    # ========================================================
    # 11. Analyze resume
    # ========================================================

    resume_analysis = analyze_resume(
        resume_text,
        detected_skills
    )

    # ========================================================
    # 12. Calculate job match
    # ========================================================

    job_match = calculate_job_match(
        detected_skills,
        job_description,
        SKILLS
    )

    # ========================================================
    # 13. Generate skill gap
    # ========================================================

    skill_gap = generate_skill_gap(
        job_match.get(
            "missing_skills",
            []
        )
    )

    # ========================================================
    # 14. Generate job recommendations
    # ========================================================

    job_recommendations = (
        generate_job_recommendations(
            job_match.get(
                "missing_skills",
                []
            )
        )
    )

    # ========================================================
    # 15. ATS keyword analysis
    # ========================================================

    ats_analysis = analyze_ats_keywords(
        resume_text,
        job_description
    )

    # ========================================================
    # 16. Get resume score
    # ========================================================

    resume_score = resume_analysis.get(
        "score",
        0
    )

    # ========================================================
    # 17. Get score breakdown
    # ========================================================

    score_breakdown = resume_analysis.get(
        "score_breakdown",
        {}
    )

    # ========================================================
    # 18. Get resume sections
    # ========================================================

    sections = resume_analysis.get(
        "sections",
        {}
    )

    # ========================================================
    # 19. Get ATS score
    # ========================================================

    ats_score = ats_analysis.get(
        "ats_score",
        0
    )

    # ========================================================
    # 20. Get job match score
    # ========================================================

    job_match_score = job_match.get(
        "match_score",
        0
    )

    # ========================================================
    # 21. Calculate weighted overall score
    # ========================================================

    overall_score = round(
        (resume_score * 0.30)
        + (job_match_score * 0.40)
        + (ats_score * 0.30)
    )

    # ========================================================
    # 22. Generate resume rating
    # ========================================================

    resume_rating = get_resume_rating(
        overall_score
    )

    # ========================================================
    # 23. Generate resume strengths
    # ========================================================

    resume_strengths = generate_resume_strengths(
        resume_score,
        detected_skills,
        sections,
        ats_score
    )

    # ========================================================
    # 24. Generate resume improvements
    # ========================================================

    resume_improvements = (
        generate_resume_improvements(
            resume_score,
            detected_skills,
            sections,
            ats_score
        )
    )

    # ========================================================
    # 25. Generate candidate profile
    # ========================================================

    candidate_profile = (
        generate_candidate_profile(
            detected_skills,
            resume_score,
            job_match_score,
            ats_score
        )
    )

    # ========================================================
    # 26. Generate PDF report
    # ========================================================

    pdf_filename = (
        "AI_Resume_Analysis_Report.pdf"
    )

    pdf_path = os.path.join(
        UPLOAD_FOLDER,
        pdf_filename
    )

    try:

        generate_pdf_report(
            pdf_path,
            overall_score,
            resume_rating,
            resume_score,
            job_match,
            ats_analysis,
            score_breakdown,
            candidate_profile,
            resume_strengths,
            resume_improvements,
            skill_gap,
            job_recommendations
        )

    except Exception:

        return (
            "Resume analysis completed, "
            "but the PDF report could not be generated."
        )

    # ========================================================
    # 27. Save analysis to database
    # ========================================================

    analysis_record = Analysis(

        user_id=session["user_id"],

        resume_name=filename,

        job_description=job_description,

        overall_score=overall_score,

        resume_score=resume_score,

        job_match_score=job_match_score,

        ats_score=ats_score,

        resume_rating=resume_rating,

        detected_skills=json.dumps(
            detected_skills
        ),

        missing_skills=json.dumps(
            job_match.get(
                "missing_skills",
                []
            )
        )
    )

    db.session.add(
        analysis_record
    )

    db.session.commit()

    # ========================================================
    # 28. General resume recommendations
    # ========================================================

    recommendations = resume_analysis.get(
        "recommendations",
        []
    )

    # ========================================================
    # 29. Display result page
    # ========================================================

    return render_template(

        "result.html",

        resume_score=resume_score,

        score_breakdown=score_breakdown,

        job_match=job_match,

        skill_gap=skill_gap,

        job_recommendations=job_recommendations,

        sections=sections,

        detected_skills=detected_skills,

        recommendations=recommendations,

        resume_text=resume_text,

        ats_analysis=ats_analysis,

        overall_score=overall_score,

        resume_rating=resume_rating,

        resume_strengths=resume_strengths,

        resume_improvements=resume_improvements,

        candidate_profile=candidate_profile,

        pdf_filename=pdf_filename
    )


# ============================================================
# DOWNLOAD PDF REPORT
# ============================================================

@main.route(
    "/download-report/<filename>"
)
def download_report(filename):

    # --------------------------------------------------------
    # Check login
    # --------------------------------------------------------

    if "user_id" not in session:

        return redirect(
            url_for(
                "main.login"
            )
        )

    return send_from_directory(
        UPLOAD_FOLDER,
        filename,
        as_attachment=True
    )


# ============================================================
# DASHBOARD
# ============================================================

@main.route("/dashboard")
def dashboard():

    # --------------------------------------------------------
    # Check login
    # --------------------------------------------------------

    if "user_id" not in session:

        return redirect(
            url_for(
                "main.login"
            )
        )

    # --------------------------------------------------------
    # Get only current user's analyses
    # --------------------------------------------------------

    analyses = Analysis.query.filter_by(
        user_id=session["user_id"]
    ).order_by(
        Analysis.created_at.desc()
    ).all()

    # --------------------------------------------------------
    # Total analyses
    # --------------------------------------------------------

    total_analyses = len(
        analyses
    )

    # --------------------------------------------------------
    # Average score
    # --------------------------------------------------------

    if total_analyses > 0:

        average_score = round(
            sum(
                analysis.overall_score
                for analysis in analyses
            )
            / total_analyses
        )

    else:

        average_score = 0

    # --------------------------------------------------------
    # Best score
    # --------------------------------------------------------

    if total_analyses > 0:

        best_score = max(
            analysis.overall_score
            for analysis in analyses
        )

    else:

        best_score = 0

    # --------------------------------------------------------
    # Display dashboard
    # --------------------------------------------------------

    return render_template(

        "dashboard.html",

        analyses=analyses,

        total_analyses=total_analyses,

        average_score=average_score,

        best_score=best_score
    )


# ============================================================
# VIEW ANALYSIS DETAILS
# ============================================================

@main.route(
    "/analysis/<int:analysis_id>"
)
def analysis_details(analysis_id):

    # --------------------------------------------------------
    # Check login
    # --------------------------------------------------------

    if "user_id" not in session:

        return redirect(
            url_for(
                "main.login"
            )
        )

    # --------------------------------------------------------
    # Get analysis belonging to current user
    # --------------------------------------------------------

    analysis = Analysis.query.filter_by(

        id=analysis_id,

        user_id=session["user_id"]

    ).first_or_404()

    # --------------------------------------------------------
    # Display analysis
    # --------------------------------------------------------

    return render_template(

        "analysis_details.html",

        analysis=analysis
    )


# ============================================================
# DELETE ANALYSIS
# ============================================================

@main.route(
    "/delete-analysis/<int:analysis_id>",
    methods=["POST"]
)
def delete_analysis(analysis_id):

    # --------------------------------------------------------
    # Check login
    # --------------------------------------------------------

    if "user_id" not in session:

        return redirect(
            url_for(
                "main.login"
            )
        )

    # --------------------------------------------------------
    # Get analysis belonging to current user
    # --------------------------------------------------------

    analysis = Analysis.query.filter_by(

        id=analysis_id,

        user_id=session["user_id"]

    ).first_or_404()

    # --------------------------------------------------------
    # Delete analysis
    # --------------------------------------------------------

    db.session.delete(
        analysis
    )

    db.session.commit()

    # --------------------------------------------------------
    # Return to dashboard
    # --------------------------------------------------------

    return redirect(
        url_for(
            "main.dashboard"
        )
    )