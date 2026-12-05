"""Creates all sample data (synthetic, no real people): job roles, resumes dataset,
sample resume PDFs and sample job descriptions. Run: python sample_data/generate_sample_data.py"""
import os
import random
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

random.seed(42)
HERE = os.path.dirname(os.path.abspath(__file__))

ROLES = {
    "Machine Learning Engineer": ("builds trains and deploys machine learning and deep learning models using python data preprocessing and model evaluation",
        ["python", "machine learning", "deep learning", "scikit-learn", "tensorflow", "pandas", "numpy", "statistics"]),
    "Web Developer": ("builds responsive websites and web applications frontend and backend with apis",
        ["html", "css", "javascript", "react", "node.js", "git", "rest api", "sql"]),
    "Data Analyst": ("analyzes data with sql and excel builds reports dashboards and data visualization to support decisions",
        ["sql", "excel", "python", "pandas", "data visualization", "statistics"]),
    "Software Engineer": ("designs develops tests and maintains software using data structures algorithms and object oriented programming",
        ["java", "python", "data structures", "algorithms", "oop", "git", "sql", "problem solving"]),
    "DevOps Engineer": ("automates deployment and infrastructure with linux docker cloud and ci cd pipelines",
        ["linux", "docker", "aws", "ci/cd", "kubernetes", "git", "python"]),
    "Cybersecurity Analyst": ("protects systems and networks monitors threats and handles security incidents",
        ["cybersecurity", "networking", "linux", "python", "problem solving"]),
}
EXTRA = ["communication", "teamwork", "git", "problem solving"]
DEGREES = ["B.Tech in Computer Science", "B.Tech in Information Technology", "BCA", "B.Sc in Computer Science"]
FIRST = ["Aarav", "Diya", "Rohan", "Sneha", "Kabir", "Meera", "Arjun", "Isha", "Neel", "Riya"]
LAST = ["Sharma", "Patel", "Das", "Nair", "Singh", "Rao", "Mishra", "Khan"]
PROJECT_IDEA = {
    "Machine Learning Engineer": ["Built a house price prediction model using scikit-learn", "Developed an image classifier with TensorFlow"],
    "Web Developer": ["Built a portfolio website using HTML CSS and JavaScript", "Developed a React shopping app with a REST API"],
    "Data Analyst": ["Analyzed sales data using SQL and Excel", "Created a visualization report of student data with pandas"],
    "Software Engineer": ["Developed a library management system in Java using OOP", "Implemented sorting and searching algorithms project"],
    "DevOps Engineer": ["Containerized an app using Docker", "Set up a CI/CD pipeline with Jenkins on Linux"],
    "Cybersecurity Analyst": ["Performed a network scan and security audit on a lab network", "Built a password strength checker in Python"],
}


def make_resume(role, n_skills=None):
    skills = ROLES[role][1][:]
    random.shuffle(skills)
    skills = skills[: n_skills or random.randint(3, len(skills))] + random.sample(EXTRA, 2)
    # noise: students often know a few skills from other fields
    other = [x for r2 in ROLES if r2 != role for x in ROLES[r2][1]]
    skills += random.sample(other, random.randint(1, 3))
    name = random.choice(FIRST) + " " + random.choice(LAST)
    return {
        "name": name, "role": role,
        "text": "\n".join([
            name, name.split()[0].lower() + "@example.com", "",
            "Education:", random.choice(DEGREES) + ", 2024-2028", "",
            "Skills:", ", ".join(sorted(set(skills))), "",
            "Projects:", "- " + random.choice(PROJECT_IDEA[role]), "",
            "Certifications:", "- Online course certificate in " + random.choice(skills), "",
            "Experience:", "- Internship project at a training company", "",
            "Interests:", random.choice(["Learning new technologies", "Open source and technology", "Building useful software", "Problem solving and technology"]),
        ])}


def main():
    pd.DataFrame([{"role": r, "description": d, "required_skills": ";".join(s)}
                  for r, (d, s) in ROLES.items()]).to_csv(os.path.join(HERE, "job_roles.csv"), index=False)
    rows = [make_resume(r) for r in ROLES for _ in range(40)]
    pd.DataFrame([{"resume_text": x["text"], "career": x["role"]} for x in rows]).to_csv(
        os.path.join(HERE, "resumes_dataset.csv"), index=False)
    # sample resume PDFs
    for role in ["Machine Learning Engineer", "Web Developer", "Data Analyst", "Software Engineer"]:
        r = make_resume(role)
        fname = "sample_resume_" + role.lower().replace(" ", "_") + ".pdf"
        c = canvas.Canvas(os.path.join(HERE, fname), pagesize=A4)
        y = 800
        for line in r["text"].splitlines():
            c.setFont("Helvetica-Bold" if line.endswith(":") else "Helvetica", 11)
            c.drawString(50, y, line)
            y -= 16
        c.save()
    jds = {
        "job_description_data_analyst.txt": "We are hiring a Data Analyst. Required skills: SQL, Excel, Python, pandas, statistics and data visualization with Tableau or Power BI. Good communication is needed to present reports.",
        "job_description_ml_engineer.txt": "Machine Learning Engineer needed. You will build and deploy models using Python, scikit-learn, TensorFlow or PyTorch. Knowledge of NLP, deep learning, pandas, numpy and Docker is a plus.",
        "job_description_web_developer.txt": "Web Developer role. Skills: HTML, CSS, JavaScript, React, Node.js, REST API, Git and SQL. Teamwork and problem solving are important.",
    }
    for name, text in jds.items():
        with open(os.path.join(HERE, name), "w") as f:
            f.write(text + "\n")
    print("Sample data created in", HERE)


if __name__ == "__main__":
    main()
