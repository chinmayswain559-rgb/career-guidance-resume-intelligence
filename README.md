# AI-Powered Career Guidance and Resume Intelligence System

A command-line AI/ML application that reads a PDF resume, finds skills and key information, recommends careers, matches the resume with job descriptions and gives personal advice using Generative AI.

## Problem Statement
Students often do not know which career fits their skills or what their resume is missing. This tool analyzes a resume and gives clear, personal guidance.

## Objectives and Key Features
- Upload a resume in PDF format and extract education, skills, certifications, projects, experience and interests
- NLP preprocessing: cleaning, tokenization, stop-word removal, stemming
- Skill identification and structured (machine-readable) profile
- Career recommendation with TF-IDF and cosine similarity (content-based filtering)
- Job description matching (text file or typed), similarity score, matching and missing skills, skill-gap report
- Generative AI assistant (Google Gemini or OpenAI): resume improvements, project rewrite (no invented achievements), professional summary, skills to learn, learning roadmap
- Interactive career chatbot that uses the resume as context
- API key in an environment variable, PDF and input validation, error handling

## Technologies and Libraries
Python, PyMuPDF, regular expressions, NLTK, Pandas, NumPy, Scikit-learn, TF-IDF, cosine similarity, Gemini/OpenAI API, Joblib, python-dotenv, ReportLab (report PDF)

## Dataset Details
All data is synthetic (made with `sample_data/generate_sample_data.py`), no real people:
- `job_roles.csv`: 6 job roles with descriptions and required skills
- `resumes_dataset.csv`: 240 sample resumes (40 per role) used for model comparison
- `sample_resume_*.pdf`: 4 sample resumes; `job_description_*.txt`: 3 sample job descriptions
Preprocessing: duplicates and missing values removed, text cleaned, stemmed, 80/20 train-test split with stratification.

## Folder Structure
```
Career_Guidance_Resume_Intelligence/
├── sample_data/        (roles, resumes, job descriptions, generator script)
├── src/
│   ├── resume_parser.py
│   ├── text_preprocessing.py
│   ├── skill_extraction.py
│   ├── career_recommendation.py
│   ├── job_matching.py
│   ├── ai_suggestions.py
│   ├── chatbot.py
│   └── model_evaluation.py
├── models/             (saved classifier)
├── reports/            (evaluation results and project report PDF)
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation
```
pip install -r requirements.txt
python sample_data/generate_sample_data.py
```
For the AI features: copy `.env.example` to `.env` and put your own key in it (`GEMINI_API_KEY=...`). The `.env` file is never uploaded. Without a key, everything works except the AI assistant and chatbot.

## How to Run
```
python main.py
```
Menu: 1 Upload resume (try `sample_data/sample_resume_data_analyst.pdf`), 2 Show information, 3 Career recommendations, 4 Job matching (try `sample_data/job_description_data_analyst.txt`), 5 AI assistant, 6 Chatbot, 7 Model evaluation, 8 Exit.

Evaluation only: `python -m src.model_evaluation`. Project report: `python reports/generate_report.py`.

## Expected Output
- Extracted profile (name, email, degrees, skills, projects...)
- Top 3 careers with match percentages
- Skill-gap report: overall match, matching skills, missing skills
- AI suggestions and chatbot answers

## Model Evaluation
Logistic Regression, Decision Tree and Random Forest are compared on TF-IDF features with accuracy, precision, recall, F1 and confusion matrix (see `reports/evaluation_results.txt`). The best model is saved with joblib in `models/`. The TF-IDF + cosine recommender is tested separately. Data is synthetic, so scores are higher than on real resumes.

## Sample Prompts
- "Suggest 5 professional improvements for this resume."
- "Rewrite each project description in a professional way. Do not add achievements, numbers or tools that are not already written."
- "Write a 3 sentence professional summary for this candidate."
- "Recommend 5 skills to learn next for <career>."
- "Create a 3 month week-by-week learning roadmap for <career>."

## Screenshots
Add terminal screenshots here (resume extraction, career recommendations, skill-gap report, AI assistant, chatbot, evaluation).

## Limitations
Fixed skill list, no OCR for scanned PDFs, synthetic data, AI needs internet and an API key and can make mistakes.

## Author
Chinmaya Swain
