def calculate_resume_quality(resume_text):
    """
    Calculate Resume Quality Score
    """

    words = len(resume_text.split())

    if words >= 500:
        return 100

    elif words >= 400:
        return 90

    elif words >= 300:
        return 80

    elif words >= 200:
        return 70

    elif words >= 100:
        return 60

    return 40


def calculate_ats_score(
    semantic_score,
    skill_score,
    resume_text
):
    """
    Final ATS Score
    """

    quality = calculate_resume_quality(resume_text)

    ats = (
        semantic_score * 0.50 +
        skill_score * 0.30 +
        quality * 0.20
    )

    return round(min(100, ats), 2)