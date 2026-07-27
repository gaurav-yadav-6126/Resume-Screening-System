import re

# Master Skill List
SKILLS_DB = {

    "python",
    "java",
    "c",
    "c++",
    "sql",
    "mysql",
    "mongodb",
    "oracle",

    "html",
    "css",
    "javascript",
    "react",
    "angular",
    "node",
    "nodejs",
    "bootstrap",

    "django",
    "flask",
    "spring",
    "spring boot",

    "machine learning",
    "deep learning",
    "data science",
    "artificial intelligence",
    "nlp",

    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "scikit learn",
    "tensorflow",
    "keras",

    "git",
    "github",
    "docker",
    "kubernetes",
    "aws",
    "azure",

    "excel",
    "power bi",
    "tableau",

    "linux",
    "api",
    "rest api"
}


def extract_skills(text):
    """
    Extract skills from text
    """

    text = text.lower()

    found_skills = set()

    for skill in SKILLS_DB:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found_skills.add(skill)

    return found_skills


def skill_match(resume_text, jd_text):
    """
    Compare Resume Skills with JD Skills
    """

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(jd_text)

    matched_skills = resume_skills.intersection(jd_skills)

    missing_skills = jd_skills - resume_skills

    if len(jd_skills) == 0:
        score = 0

    else:
        score = round(
            (len(matched_skills) / len(jd_skills)) * 100,
            2
        )

    return {
        "score": score,
        "resume_skills": sorted(list(resume_skills)),
        "jd_skills": sorted(list(jd_skills)),
        "matched_skills": sorted(list(matched_skills)),
        "missing_skills": sorted(list(missing_skills))
    }