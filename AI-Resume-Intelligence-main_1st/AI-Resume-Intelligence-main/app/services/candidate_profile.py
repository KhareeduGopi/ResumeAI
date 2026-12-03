def generate_candidate_profile(
    detected_skills,
    resume_score,
    job_match_score,
    ats_score
):
    """
    Generate an AI-style candidate profile
    based on resume analysis results.
    """

    profile = []

    # Technical skills
    if len(detected_skills) >= 5:
        profile.append(
            "The candidate demonstrates strong technical skills."
        )
    elif len(detected_skills) >= 3:
        profile.append(
            "The candidate demonstrates a good foundation "
            "of technical skills."
        )
    else:
        profile.append(
            "The candidate has a limited number of detected "
            "technical skills."
        )

    # Resume quality
    if resume_score >= 80:
        profile.append(
            "The resume has a strong overall structure and content."
        )
    elif resume_score >= 60:
        profile.append(
            "The resume has a good overall structure "
            "with some areas for improvement."
        )
    else:
        profile.append(
            "The resume needs improvement in its structure "
            "and content."
        )

    # Job match
    if job_match_score >= 80:
        profile.append(
            "The candidate's skills closely match the selected job."
        )
    elif job_match_score >= 50:
        profile.append(
            "The candidate has a moderate match with the selected job."
        )
    else:
        profile.append(
            "The candidate has a low match with the selected job "
            "and should develop additional relevant skills."
        )

    # ATS
    if ats_score >= 80:
        profile.append(
            "The resume has strong ATS keyword alignment."
        )
    elif ats_score >= 50:
        profile.append(
            "The resume has moderate ATS keyword alignment."
        )
    else:
        profile.append(
            "The resume has low ATS keyword alignment "
            "with the selected job description."
        )

    return " ".join(profile)