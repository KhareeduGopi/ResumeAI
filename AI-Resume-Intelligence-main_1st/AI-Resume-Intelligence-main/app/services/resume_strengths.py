def generate_resume_strengths(
    resume_score,
    detected_skills,
    sections,
    ats_score
):
    """
    Generate positive strengths based on resume analysis.
    """

    strengths = []


    # --------------------------------------------------------
    # 1. Technical Skills
    # --------------------------------------------------------

    if len(detected_skills) >= 5:

        strengths.append(
            "Strong technical skills detected in the resume."
        )

    elif len(detected_skills) >= 3:

        strengths.append(
            "Good number of technical skills detected."
        )


    # --------------------------------------------------------
    # 2. Education
    # --------------------------------------------------------

    if sections.get("Education"):

        strengths.append(
            "Education section is clearly present."
        )


    # --------------------------------------------------------
    # 3. Projects
    # --------------------------------------------------------

    if sections.get("Projects"):

        strengths.append(
            "Projects section is included, demonstrating practical experience."
        )


    # --------------------------------------------------------
    # 4. Experience
    # --------------------------------------------------------

    if sections.get("Experience"):

        strengths.append(
            "Experience or internship information is included."
        )


    # --------------------------------------------------------
    # 5. Certifications
    # --------------------------------------------------------

    if sections.get("Certifications"):

        strengths.append(
            "Relevant certifications are included."
        )


    # --------------------------------------------------------
    # 6. Achievements
    # --------------------------------------------------------

    if sections.get("Achievements"):

        strengths.append(
            "Achievements or accomplishments are highlighted."
        )


    # --------------------------------------------------------
    # 7. ATS Score
    # --------------------------------------------------------

    if ats_score >= 80:

        strengths.append(
            "Strong ATS keyword alignment with the selected job."
        )

    elif ats_score >= 60:

        strengths.append(
            "Good ATS keyword alignment with the selected job."
        )


    # --------------------------------------------------------
    # 8. Resume Score
    # --------------------------------------------------------

    if resume_score >= 80:

        strengths.append(
            "Overall resume structure and content are strong."
        )

    elif resume_score >= 60:

        strengths.append(
            "Resume has a good overall structure."
        )


    # --------------------------------------------------------
    # Return strengths
    # --------------------------------------------------------

    return strengths