import re


SKILLS = [
    # Programming Languages
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "TypeScript",

    # Web Technologies
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Flask",
    "Django",

    # Databases
    "SQL",
    "MySQL",
    "MongoDB",

    # Data / AI
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Pandas",
    "NumPy",
    "Scikit-learn",

    # Tools
    "Git",
    "GitHub",
    "Docker",
    "VS Code",

    # Computer Science
    "Data Structures",
    "Algorithms",
    "DBMS",
    "Operating Systems",
    "Computer Networks",

    # Other
    "Problem Solving",
    "REST API",
]


def extract_skills(text):

    detected_skills = []

    text_lower = text.lower()

    for skill in SKILLS:

        skill_lower = skill.lower()

        if re.search(
            r"\b" + re.escape(skill_lower) + r"\b",
            text_lower
        ):
            detected_skills.append(skill)

    return detected_skills