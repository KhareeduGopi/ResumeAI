def analyze_resume(text, detected_skills):
    """
    Analyze resume sections and calculate
    resume score with score breakdown.
    """

    text_lower = text.lower()

    # =========================================================
    # 1. CHECK RESUME SECTIONS
    # =========================================================

    sections = {
        "Education": False,
        "Skills": False,
        "Projects": False,
        "Experience": False,
        "Certifications": False,
        "Achievements": False
    }

    section_keywords = {
        "Education": ["education", "academic"],
        "Skills": ["technical skills", "skills"],
        "Projects": ["projects", "project"],
        "Experience": [
            "experience",
            "work experience",
            "internship"
        ],
        "Certifications": [
            "certification",
            "certifications",
            "certificate"
        ],
        "Achievements": [
            "achievement",
            "achievements",
            "awards"
        ]
    }

    # Check whether each section exists
    for section, keywords in section_keywords.items():

        for keyword in keywords:

            if keyword in text_lower:

                sections[section] = True

                break


    # =========================================================
    # 2. CALCULATE SKILLS SCORE
    # =========================================================

    if len(detected_skills) >= 5:

        skills_score = 25

    elif len(detected_skills) >= 3:

        skills_score = 20

    elif len(detected_skills) >= 1:

        skills_score = 10

    else:

        skills_score = 0


    # =========================================================
    # 3. CALCULATE SECTION SCORES
    # =========================================================

    education_score = 20 if sections["Education"] else 0

    projects_score = 20 if sections["Projects"] else 0

    experience_score = 15 if sections["Experience"] else 0

    certifications_score = (
        10 if sections["Certifications"] else 0
    )

    achievements_score = (
        10 if sections["Achievements"] else 0
    )


    # =========================================================
    # 4. CALCULATE TOTAL RESUME SCORE
    # =========================================================

    score = (
        skills_score
        + education_score
        + projects_score
        + experience_score
        + certifications_score
        + achievements_score
    )


    # =========================================================
    # 5. CREATE SCORE BREAKDOWN
    # =========================================================

    score_breakdown = {
        "Skills": skills_score,
        "Education": education_score,
        "Projects": projects_score,
        "Experience": experience_score,
        "Certifications": certifications_score,
        "Achievements": achievements_score
    }


    # =========================================================
    # 6. GENERATE RECOMMENDATIONS
    # =========================================================

    recommendations = []

    if not sections["Experience"]:

        recommendations.append(
            "Add internship or work experience if available."
        )

    if not sections["Certifications"]:

        recommendations.append(
            "Add relevant technical certifications."
        )

    if not sections["Achievements"]:

        recommendations.append(
            "Add achievements, hackathons, or academic accomplishments."
        )

    if len(detected_skills) < 5:

        recommendations.append(
            "Add more relevant technical skills."
        )

    if not sections["Projects"]:

        recommendations.append(
            "Add at least one strong technical project."
        )


    # =========================================================
    # 7. RETURN ANALYSIS
    # =========================================================

    return {

        "sections": sections,

        "score": score,

        "score_breakdown": score_breakdown,

        "recommendations": recommendations

    }