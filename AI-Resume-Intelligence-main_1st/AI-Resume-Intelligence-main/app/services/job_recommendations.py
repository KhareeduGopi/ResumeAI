def generate_job_recommendations(missing_skills):
    """
    Generate job-specific recommendations based on
    skills missing from the resume.
    """

    recommendations = []

    for skill in missing_skills:

        skill_lower = skill.lower()

        if skill_lower == "python":
            recommendations.append(
                "Highlight your Python programming experience "
                "in your Skills and Projects sections."
            )

        elif skill_lower == "javascript":
            recommendations.append(
                "Add JavaScript experience to your Skills or Projects "
                "section if you have worked with it."
            )

        elif skill_lower == "html":
            recommendations.append(
                "Mention HTML experience in your Skills or Web Development projects."
            )

        elif skill_lower == "css":
            recommendations.append(
                "Mention CSS experience and describe relevant web projects."
            )

        elif skill_lower == "react":
            recommendations.append(
                "Consider adding a React project to demonstrate frontend development skills."
            )

        elif skill_lower == "node.js":
            recommendations.append(
                "Highlight Node.js experience in your Projects or Experience section "
                "if applicable."
            )

        elif skill_lower == "flask":
            recommendations.append(
                "Consider adding a Flask-based project to demonstrate backend development."
            )

        elif skill_lower == "django":
            recommendations.append(
                "Consider mentioning Django projects or backend development experience."
            )

        elif skill_lower == "sql":
            recommendations.append(
                "Highlight SQL and database experience in your Projects or Skills section."
            )

        elif skill_lower == "mysql":
            recommendations.append(
                "Mention MySQL experience and describe database-related projects."
            )

        elif skill_lower == "mongodb":
            recommendations.append(
                "Mention MongoDB experience if you have worked on database-driven projects."
            )

        elif skill_lower == "git":
            recommendations.append(
                "Mention Git usage in your Projects or Experience section."
            )

        elif skill_lower == "github":
            recommendations.append(
                "Add your GitHub experience and relevant repositories to your resume."
            )

        elif skill_lower == "rest api":
            recommendations.append(
                "Highlight REST API development or API integration experience "
                "if applicable."
            )

        elif skill_lower == "api":
            recommendations.append(
                "Mention API integration or API development experience in your projects."
            )

        elif skill_lower == "data structures":
            recommendations.append(
                "Highlight your Data Structures knowledge, especially in technical projects."
            )

        elif skill_lower == "algorithms":
            recommendations.append(
                "Mention Algorithms knowledge and relevant problem-solving experience."
            )

        elif skill_lower == "machine learning":
            recommendations.append(
                "Add relevant Machine Learning projects or experience if applicable."
            )

        elif skill_lower == "deep learning":
            recommendations.append(
                "Mention Deep Learning projects or frameworks you have worked with."
            )

        elif skill_lower == "artificial intelligence":
            recommendations.append(
                "Highlight Artificial Intelligence projects or coursework if relevant."
            )

        elif skill_lower == "tensorflow":
            recommendations.append(
                "Mention TensorFlow projects or practical experience if applicable."
            )

        elif skill_lower == "pytorch":
            recommendations.append(
                "Mention PyTorch projects or practical experience if applicable."
            )

        elif skill_lower == "aws":
            recommendations.append(
                "Highlight AWS experience and specify the AWS services you have used."
            )

        elif skill_lower == "docker":
            recommendations.append(
                "Mention Docker experience and explain how you used it in projects."
            )

        elif skill_lower == "data science":
            recommendations.append(
                "Highlight Data Science projects, tools, and practical experience."
            )

        elif skill_lower == "data analysis":
            recommendations.append(
                "Mention Data Analysis projects and tools such as Pandas or NumPy."
            )

        elif skill_lower == "pandas":
            recommendations.append(
                "Highlight Pandas usage in your data analysis or Python projects."
            )

        elif skill_lower == "numpy":
            recommendations.append(
                "Mention NumPy experience in relevant Python or data projects."
            )

        elif skill_lower == "communication":
            recommendations.append(
                "Highlight communication skills through teamwork, presentations, "
                "or project experience."
            )

        elif skill_lower == "problem solving":
            recommendations.append(
                "Highlight problem-solving experience through projects, coding challenges, "
                "or technical achievements."
            )

        elif skill_lower == "teamwork":
            recommendations.append(
                "Mention team-based projects and explain your contribution."
            )

        elif skill_lower == "leadership":
            recommendations.append(
                "Highlight leadership responsibilities in projects, clubs, or activities."
            )

        else:
            recommendations.append(
                f"Consider adding '{skill}' to your resume if you have "
                f"relevant experience with it."
            )

    if not recommendations:
        recommendations.append(
            "Your resume matches the detected job requirements well. "
            "Continue tailoring your resume to the specific job description."
        )

    return recommendations