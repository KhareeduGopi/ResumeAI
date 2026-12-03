def generate_resume_improvements(
    resume_score,
    detected_skills,
    sections,
    ats_score
):
    """
    Generate improvement suggestions based on
    resume structure, skills, and ATS score.
    """

    improvements = []

    # ========================================================
    # 1. CHECK TECHNICAL SKILLS
    # ========================================================

    if len(detected_skills) < 3:

        improvements.append({
            "title": "Add More Technical Skills",
            "description":
                "Your resume contains very few detected technical skills. "
                "Add relevant programming languages, frameworks, databases, "
                "and tools that you actually know."
        })

    elif len(detected_skills) < 5:

        improvements.append({
            "title": "Increase Technical Skills",
            "description":
                "Consider adding more relevant technical skills "
                "that you have actually used in your coursework or projects."
        })


    # ========================================================
    # 2. CHECK EXPERIENCE
    # ========================================================

    if not sections.get("Experience"):

        improvements.append({
            "title": "Add Experience or Internship",
            "description":
                "No experience or internship section was detected. "
                "If you have internship, training, freelance, or practical "
                "experience, include it in your resume."
        })


    # ========================================================
    # 3. CHECK PROJECTS
    # ========================================================

    if not sections.get("Projects"):

        improvements.append({
            "title": "Add Technical Projects",
            "description":
                "A projects section was not detected. "
                "Add academic or personal projects and mention "
                "the technologies used and your contribution."
        })

    else:

        improvements.append({
            "title": "Strengthen Project Descriptions",
            "description":
                "Your projects section is present. Improve project descriptions "
                "by explaining the problem, technologies used, and your "
                "specific contribution."
        })


    # ========================================================
    # 4. CHECK CERTIFICATIONS
    # ========================================================

    if not sections.get("Certifications"):

        improvements.append({
            "title": "Add Relevant Certifications",
            "description":
                "No certifications section was detected. "
                "Add relevant technical certifications or completed "
                "courses that support your target job."
        })


    # ========================================================
    # 5. CHECK ACHIEVEMENTS
    # ========================================================

    if not sections.get("Achievements"):

        improvements.append({
            "title": "Add Achievements",
            "description":
                "Consider adding hackathons, coding achievements, "
                "academic accomplishments, awards, or other relevant "
                "achievements."
        })


    # ========================================================
    # 6. CHECK ATS SCORE
    # ========================================================

    if ats_score < 50:

        improvements.append({
            "title": "Improve ATS Keyword Alignment",
            "description":
                "Your ATS keyword score is low. Review the job description "
                "and include relevant keywords in your resume where they "
                "accurately describe your skills or experience."
        })

    elif ats_score < 80:

        improvements.append({
            "title": "Improve ATS Keyword Alignment",
            "description":
                "Your ATS keyword score is moderate. Add relevant job "
                "keywords where they naturally fit your Skills, Projects, "
                "or Experience sections."
        })


    # ========================================================
    # 7. CHECK RESUME SCORE
    # ========================================================

    if resume_score < 50:

        improvements.append({
            "title": "Improve Overall Resume Structure",
            "description":
                "Your overall resume score is low. Focus on improving "
                "technical skills, projects, experience, certifications, "
                "and important resume sections."
        })

    elif resume_score < 80:

        improvements.append({
            "title": "Strengthen Your Resume",
            "description":
                "Your resume has a reasonable structure, but improving "
                "the missing sections and adding stronger project or "
                "experience details can increase your score."
        })


    # ========================================================
    # 8. IF EVERYTHING IS STRONG
    # ========================================================

    if not improvements:

        improvements.append({
            "title": "Resume Looks Strong",
            "description":
                "Your resume contains the major sections and has a strong "
                "overall structure. Continue tailoring it to each job "
                "description."
        })


    return improvements