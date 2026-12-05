"""Job description analysis, matching and skill-gap report."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.skill_extraction import extract_skills
from src.text_preprocessing import preprocess


def match_job(profile, job_text):
    """Compare the resume profile with a job description."""
    if len(job_text.strip()) < 20:
        raise ValueError("Job description is too short")
    job_skills = extract_skills(job_text)
    have = sorted(set(profile["skills"]) & set(job_skills))
    missing = sorted(set(job_skills) - set(profile["skills"]))
    docs = [preprocess(profile["raw_text"]), preprocess(job_text)]
    matrix = TfidfVectorizer().fit_transform(docs)
    text_score = float(cosine_similarity(matrix[0], matrix[1])[0][0]) * 100
    skill_score = len(have) / len(job_skills) * 100 if job_skills else 0.0
    overall = round(0.5 * text_score + 0.5 * skill_score, 1)
    return {"job_skills": job_skills, "matching": have, "missing": missing,
            "text_similarity": round(text_score, 1), "skill_match": round(skill_score, 1),
            "overall": overall}


def skill_gap_report(result):
    """Readable skill-gap report."""
    lines = ["===== Skill Gap Report =====",
             "Overall match   : " + str(result["overall"]) + "%",
             "Text similarity : " + str(result["text_similarity"]) + "% (TF-IDF cosine)",
             "Skill match     : " + str(result["skill_match"]) + "%",
             "Skills required : " + (", ".join(result["job_skills"]) or "none found"),
             "You have        : " + (", ".join(result["matching"]) or "none"),
             "You are missing : " + (", ".join(result["missing"]) or "none")]
    if result["missing"]:
        lines.append("Priority: learn " + ", ".join(result["missing"][:3]) + " first.")
    else:
        lines.append("Your skills cover this job description.")
    return "\n".join(lines)
