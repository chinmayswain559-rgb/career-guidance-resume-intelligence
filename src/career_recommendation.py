"""Career recommendation: TF-IDF + cosine similarity (content-based filtering)
and a saved ML classifier trained in model_evaluation.py."""
import os
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.text_preprocessing import preprocess

ROLES_FILE = os.path.join("sample_data", "job_roles.csv")
CLASSIFIER_FILE = os.path.join("models", "career_classifier.pkl")


def load_roles():
    return pd.read_csv(ROLES_FILE)


def role_text(row):
    return row["description"] + " " + row["required_skills"].replace(";", " ")


def recommend_careers(profile, top_n=3):
    """Compare the candidate profile with every job role. Returns [(role, score%)]."""
    roles = load_roles()
    candidate = " ".join([profile["raw_text"], " ".join(profile["skills"]) * 2])
    docs = [preprocess(role_text(r)) for _, r in roles.iterrows()] + [preprocess(candidate)]
    matrix = TfidfVectorizer().fit_transform(docs)          # words -> TF-IDF numbers
    sims = cosine_similarity(matrix[-1], matrix[:-1])[0]    # closeness to each role
    ranked = sorted(zip(roles["role"], sims), key=lambda x: -x[1])[:top_n]
    return [(role, round(float(s) * 100, 1)) for role, s in ranked]


def classifier_prediction(profile):
    """Optional: prediction of the trained ML model (if models/career_classifier.pkl exists)."""
    if not os.path.exists(CLASSIFIER_FILE):
        return None
    model = joblib.load(CLASSIFIER_FILE)
    return model.predict([preprocess(profile["raw_text"])])[0]
