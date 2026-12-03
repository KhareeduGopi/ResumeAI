import re


def skill_exists(skill, text):
    """
    Check whether a skill exists as a complete word or phrase.
    Prevents false matches such as:
    C -> developer
    Java -> JavaScript
    """

    if not text:
        return False

    pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

    return re.search(pattern, text.lower()) is not None


def calculate_job_match(resume_skills, job_description, all_skills):
    """
    Compare resume skills with skills required in a job description.
    """

    # Make sure inputs are valid
    resume_skills = resume_skills or []
    job_description = job_description or ""
    all_skills = all_skills or []

    # ---------------------------------------------------------
    # Find skills mentioned in the job description
    # ---------------------------------------------------------

    required_skills = []

    for skill in all_skills:

        if skill_exists(skill, job_description):
            required_skills.append(skill)

    # ---------------------------------------------------------
    # Compare resume skills with required job skills
    # ---------------------------------------------------------

    matched_skills = []
    missing_skills = []

    resume_skills_lower = {
        skill.lower().strip()
        for skill in resume_skills
    }

    for skill in required_skills:

        if skill.lower().strip() in resume_skills_lower:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # ---------------------------------------------------------
    # Calculate match percentage
    # ---------------------------------------------------------

    if required_skills:

        match_score = round(
            (len(matched_skills) / len(required_skills)) * 100
        )

    else:

        match_score = 0

    # ---------------------------------------------------------
    # Return complete result
    # ---------------------------------------------------------

    return {
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_score": match_score
    }