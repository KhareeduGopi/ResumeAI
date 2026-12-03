SKILL_PRIORITY = {

    "SQL": {
        "priority": "High",
        "reason": "SQL is important for working with databases and backend applications."
    },

    "Git": {
        "priority": "High",
        "reason": "Git is widely used for version control and collaborative software development."
    },

    "GitHub": {
        "priority": "High",
        "reason": "GitHub is commonly used for source-code hosting, collaboration, and portfolio projects."
    },

    "Flask": {
        "priority": "High",
        "reason": "Flask helps Python developers build web applications and backend APIs."
    },

    "REST API": {
        "priority": "High",
        "reason": "REST APIs are important for communication between frontend and backend applications."
    },

    "Problem Solving": {
        "priority": "High",
        "reason": "Problem-solving ability is important for coding tests and technical interviews."
    },

    "Data Structures": {
        "priority": "High",
        "reason": "Data structures are fundamental for coding interviews and efficient programming."
    },

    "C": {
        "priority": "Medium",
        "reason": "C provides strong fundamentals in programming, memory, and low-level concepts."
    },

    "Python": {
        "priority": "High",
        "reason": "Python is widely used in software development, automation, data science, and backend development."
    },

    "Java": {
        "priority": "High",
        "reason": "Java is widely used in enterprise software and backend development."
    },

    "JavaScript": {
        "priority": "High",
        "reason": "JavaScript is an important language for web application development."
    },

    "HTML": {
        "priority": "Medium",
        "reason": "HTML is a fundamental technology for creating web pages."
    }
}


def generate_skill_gap(missing_skills):
    """
    Generate a personalized skill gap analysis.
    """

    skill_gap = []

    for skill in missing_skills:

        information = SKILL_PRIORITY.get(
            skill,
            {
                "priority": "Medium",
                "reason": "This skill is required by the target job."
            }
        )

        skill_gap.append(
            {
                "skill": skill,
                "priority": information["priority"],
                "reason": information["reason"]
            }
        )

    return skill_gap