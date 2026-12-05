"""Builds reports/Project_Report.pdf using the saved evaluation results.
Run from the project folder: python reports/generate_report.py"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted

styles = getSampleStyleSheet()
H, B = styles["Heading2"], styles["BodyText"]
results = open(os.path.join("reports", "evaluation_results.txt")).read() if os.path.exists(
    os.path.join("reports", "evaluation_results.txt")) else "Run model evaluation first (main.py option 7)."

ai_file = os.path.join("reports", "ai_outputs.txt")
ai_out = open(ai_file, encoding="utf-8").read() if os.path.exists(ai_file) else "No AI outputs saved yet. Run main.py options 5 and 6 with an API key."

SECTIONS = [
    ("1. Introduction", "Choosing a career and writing a good resume are hard for students. This project is a command-line application that reads a PDF resume, finds the candidate's skills, recommends careers, compares the resume with a job description and uses Generative AI to give personal advice."),
    ("2. Problem Statement and Objectives", "Problem: students do not know which career fits their skills or what their resume is missing. Objectives: (1) extract information from PDF resumes, (2) identify skills with NLP, (3) recommend careers with TF-IDF and cosine similarity, (4) match resumes with job descriptions and report skill gaps, (5) give AI-based resume and career guidance through an assistant and chatbot, (6) keep API keys safe."),
    ("3. Methodology and System Workflow", "Workflow: PDF resume -> text extraction (PyMuPDF) -> preprocessing (cleaning, tokenization, stop-word removal, stemming) -> structured profile (education, skills, certifications, projects, experience, interests) -> career recommendation (TF-IDF + cosine similarity against job roles) -> job matching and skill-gap report -> Generative AI assistant and chatbot using the profile as context."),
    ("4. Dataset Description", "All data is synthetic and created by sample_data/generate_sample_data.py, so no real person's data is used. job_roles.csv has 6 job roles with descriptions and required skills. resumes_dataset.csv has 240 sample resumes (40 per role) with a few skills from other fields added as noise. There are 4 sample resume PDFs and 3 sample job descriptions. Duplicates and missing values are removed. The data is split 80% train and 20% test with stratification."),
    ("5. Implementation Details", "Modules in src/: resume_parser.py (PDF validation and reading), text_preprocessing.py (NLP pipeline with NLTK Porter stemmer), skill_extraction.py (skill list matching and section extraction with regular expressions), career_recommendation.py (TF-IDF and cosine similarity, plus the saved classifier), job_matching.py (skills required, matching, missing, similarity score), ai_suggestions.py (Gemini or OpenAI API, prompt design, error handling), chatbot.py (multi-question terminal chatbot). API keys are read from environment variables with python-dotenv. Prompts tell the AI to use only facts from the resume and never invent achievements."),
    ("6. Model Development and Evaluation", "Three classifiers (Logistic Regression, Decision Tree, Random Forest) were trained on TF-IDF features of the resume text with 5-fold cross-validation. The best model is saved with joblib in models/. The TF-IDF and cosine similarity recommender was also tested on 60 resumes. Results are from synthetic data, so scores are higher than they would be on real resumes."),
    ("7. Sample Inputs and Outputs", "Input: sample_data/sample_resume_data_analyst.pdf and sample_data/job_description_data_analyst.txt. The app prints the extracted profile, the top 3 careers with match percentages, and a skill-gap report listing matching and missing skills. AI outputs for the assistant and chatbot are shown in the README screenshots."),
    ("8. Limitations and Conclusion", "Limitations: skills come from a fixed list, so unknown skills are missed; scanned image PDFs cannot be read; the dataset is synthetic; AI answers need an internet connection and an API key and can be wrong, so the user should check them. Conclusion: the system covers resume parsing, NLP, career recommendation, job matching and Generative AI in a simple command-line tool."),
    ("9. Future Enhancements", "Use spaCy for named entity recognition, add OCR for scanned resumes, train on a real public resume dataset, add more job roles, support more resume sections and languages, and export the AI suggestions as a new resume PDF."),
]

doc = SimpleDocTemplate(os.path.join("reports", "Project_Report.pdf"), pagesize=A4,
                        leftMargin=50, rightMargin=50, topMargin=50, bottomMargin=50)
story = [Paragraph("AI-Powered Career Guidance and Resume Intelligence System", styles["Title"]),
         Paragraph("Project Report - Major Project, AI/ML with Python Training Program, October 2026 Batch", B),
         Paragraph("Author: Chinmaya Swain", B), Spacer(1, 12)]
for title, body in SECTIONS:
    story += [Paragraph(title, H), Paragraph(body, B)]
    if title.startswith("6."):
        story.append(Preformatted(results, styles["Code"], maxLineLength=90))
    if title.startswith("7."):
        story.append(Paragraph("Sample AI outputs (real responses saved by the app):", B))
        story.append(Preformatted(ai_out[:6000], styles["Code"], maxLineLength=85))
doc.build(story)
print("Saved reports/Project_Report.pdf")
