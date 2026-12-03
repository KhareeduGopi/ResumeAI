import re


def skill_exists(skill, text):
    """
    Check whether a keyword exists as a complete word or phrase.
    """

    pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

    return re.search(pattern, text.lower()) is not None


def analyze_ats_keywords(resume_text, job_description):
    """
    Compare important keywords from the job description
    with the uploaded resume and generate ATS recommendations.
    """

    resume_text = resume_text.lower()
    job_description = job_description.lower()


    # --------------------------------------------------------
    # Important technical and soft-skill keywords
    # --------------------------------------------------------

    keywords = [

        # Programming Languages
        "python",
        "java",
        "javascript",
        "c++",
        "c",
        "c#",

        # Web Technologies
        "html",
        "css",
        "react",
        "node.js",
        "flask",
        "django",

        # Databases
        "sql",
        "mysql",
        "mongodb",
        "postgresql",
        "oracle",

        # Version Control
        "git",
        "github",
        "gitlab",

        # APIs
        "rest api",
        "api",

        # Computer Science
        "data structures",
        "algorithms",
        "object oriented programming",
        "oops",

        # AI / ML
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "tensorflow",
        "pytorch",

        # Cloud / DevOps
        "aws",
        "azure",
        "docker",
        "kubernetes",

        # Data
        "data science",
        "data analysis",
        "pandas",
        "numpy",

        # Soft Skills
        "communication",
        "problem solving",
        "teamwork",
        "leadership"
    ]


    # --------------------------------------------------------
    # Find keywords required by the job
    # --------------------------------------------------------

    required_keywords = []

    for keyword in keywords:

        if skill_exists(keyword, job_description):

            required_keywords.append(keyword)


    # --------------------------------------------------------
    # Compare resume with required keywords
    # --------------------------------------------------------

    found_keywords = []
    missing_keywords = []

    for keyword in required_keywords:

        if skill_exists(keyword, resume_text):

            found_keywords.append(keyword)

        else:

            missing_keywords.append(keyword)


    # --------------------------------------------------------
    # Calculate ATS Score
    # --------------------------------------------------------

    total_keywords = len(required_keywords)

    if total_keywords > 0:

        ats_score = round(
            (len(found_keywords) / total_keywords) * 100
        )

    else:

        ats_score = 0


    # --------------------------------------------------------
    # Generate ATS Recommendations
    # --------------------------------------------------------

    ats_recommendations = []

    if missing_keywords:

        ats_recommendations.append(
            "Consider adding the missing job-related keywords "
            "to your resume if you have relevant experience."
        )

        for keyword in missing_keywords:

            ats_recommendations.append(
                f"Mention '{keyword}' in your Skills, Projects, "
                f"or Experience section if applicable."
            )

    else:

        ats_recommendations.append(
            "Your resume contains all the important keywords "
            "detected from the job description."
        )


    # --------------------------------------------------------
    # Additional ATS recommendations
    # --------------------------------------------------------

    if ats_score < 50:

        ats_recommendations.append(
            "Your ATS keyword match is low. Review the job "
            "description and add relevant skills that you actually possess."
        )

    elif ats_score < 80:

        ats_recommendations.append(
            "Your ATS keyword match is moderate. Add more "
            "relevant keywords where appropriate."
        )

    else:

        ats_recommendations.append(
            "Your ATS keyword match is strong. Keep your resume "
            "closely aligned with the job description."
        )


    # --------------------------------------------------------
    # Return ATS analysis
    # --------------------------------------------------------

    return {

        "ats_score": ats_score,

        "found_keywords": found_keywords,

        "missing_keywords": missing_keywords,

        "ats_recommendations": ats_recommendations

    }