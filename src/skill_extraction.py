"""Skill identification and structured information extraction from resume text."""
import re

# skill name -> words that count as a match
SKILLS = {
    "python": ["python"], "java": ["java"], "c++": ["c++"], "c": [" c programming", "c language"],
    "javascript": ["javascript", "js"], "sql": ["sql", "mysql", "postgresql"],
    "html": ["html"], "css": ["css"], "react": ["react"], "node.js": ["node.js", "nodejs"],
    "git": ["git", "github"], "linux": ["linux"], "docker": ["docker"], "aws": ["aws"],
    "machine learning": ["machine learning", "ml"], "deep learning": ["deep learning"],
    "nlp": ["nlp", "natural language processing"], "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"], "scikit-learn": ["scikit-learn", "sklearn"],
    "pandas": ["pandas"], "numpy": ["numpy"], "statistics": ["statistics"],
    "data visualization": ["visualization", "matplotlib", "seaborn", "tableau", "power bi"],
    "excel": ["excel"], "data structures": ["data structures"], "algorithms": ["algorithms"],
    "oop": ["oop", "object oriented", "object-oriented"], "rest api": ["rest api", "api"],
    "flask": ["flask"], "django": ["django"], "communication": ["communication"],
    "teamwork": ["teamwork"], "problem solving": ["problem solving"],
    "networking": ["networking"], "cybersecurity": ["cybersecurity", "security"],
    "ci/cd": ["ci/cd", "jenkins"], "kubernetes": ["kubernetes"],
}

SECTION_NAMES = {
    "education": ["education", "academic"],
    "skills": ["skills", "technical skills"],
    "certifications": ["certifications", "certificates", "certification"],
    "projects": ["projects", "project"],
    "experience": ["experience", "work experience", "internship", "internships"],
    "interests": ["interests", "professional interests", "career interests", "objective"],
}


def extract_skills(text):
    """Find known skills in the text. Short words are matched as whole words."""
    t = " " + text.lower() + " "
    found = []
    for skill, keys in SKILLS.items():
        for k in keys:
            pattern = r"(?<![a-z0-9])" + re.escape(k.strip()) + r"(?![a-z0-9])"
            if re.search(pattern, t):
                found.append(skill)
                break
    return sorted(found)


def split_sections(text):
    """Split resume text into sections using heading lines like 'Education:'."""
    sections = {name: "" for name in SECTION_NAMES}
    current = None
    for line in text.splitlines():
        stripped = line.strip()
        heading = re.sub(r"[:\-\s]+$", "", stripped.lower())
        matched = None
        content = ""
        for name, aliases in SECTION_NAMES.items():
            if heading in aliases:
                matched = name
            else:
                # heading with content on the same line, e.g. "Skills: Python, SQL"
                for a in aliases:
                    if stripped.lower().startswith(a + ":"):
                        matched = name
                        content = stripped[len(a) + 1:].strip()
                        break
            if matched:
                break
        if matched:
            current = matched
            if content:
                sections[current] += content + "\n"
        elif current and stripped:
            sections[current] += stripped + "\n"
    return {k: v.strip() for k, v in sections.items()}


def extract_profile(text):
    """Turn raw resume text into a structured dictionary (machine-readable data)."""
    sections = split_sections(text)
    email = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    degree = re.findall(r"(b\.?\s?tech|m\.?\s?tech|b\.?sc|m\.?sc|bca|mca|b\.?e\b|mba|diploma)", text.lower())
    years = re.findall(r"(\d+)\+?\s*(?:years?|yrs?)", text.lower())
    return {
        "name": text.strip().splitlines()[0].strip() if text.strip() else "",
        "email": email.group(0) if email else "",
        "education": sections["education"],
        "degrees": sorted(set(d.replace(" ", "").replace(".", "") for d in degree)),
        "skills": extract_skills(text),
        "certifications": sections["certifications"],
        "projects": sections["projects"],
        "experience": sections["experience"],
        "years_experience": max([int(y) for y in years], default=0),
        "interests": sections["interests"],
        "raw_text": text,
    }
