"""Model development and evaluation on the sample resume dataset (resumes_dataset.csv).
Compares Logistic Regression, Decision Tree and Random Forest on TF-IDF features,
and evaluates the TF-IDF + cosine recommender. Saves the best model with joblib."""
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from src.text_preprocessing import preprocess
from src.skill_extraction import extract_skills
from src.career_recommendation import recommend_careers, CLASSIFIER_FILE

DATA_FILE = os.path.join("sample_data", "resumes_dataset.csv")
REPORT_FILE = os.path.join("reports", "evaluation_results.txt")


def run_evaluation():
    df = pd.read_csv(DATA_FILE).drop_duplicates().dropna()   # cleaning
    df["clean"] = df["resume_text"].apply(preprocess)         # NLP preprocessing
    X_train, X_test, y_train, y_test = train_test_split(
        df["clean"], df["career"], test_size=0.2, random_state=42, stratify=df["career"])
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(random_state=42),
    }
    out = ["Rows: " + str(len(df)) + " | Train: " + str(len(X_train)) + " | Test: " + str(len(X_test))]
    best_pipe, best_acc, best_name = None, -1, ""
    for name, clf in models.items():
        pipe = Pipeline([("tfidf", TfidfVectorizer()), ("model", clf)])
        cv = cross_val_score(pipe, X_train, y_train, cv=5).mean()   # 5-fold cross-validation
        pipe.fit(X_train, y_train)
        pred = pipe.predict(X_test)
        acc = accuracy_score(y_test, pred)
        out += ["", "== " + name + " ==",
                "CV accuracy: " + str(round(cv, 3)),
                "Accuracy   : " + str(round(acc, 3)),
                "Precision  : " + str(round(precision_score(y_test, pred, average="weighted", zero_division=0), 3)),
                "Recall     : " + str(round(recall_score(y_test, pred, average="weighted", zero_division=0), 3)),
                "F1 score   : " + str(round(f1_score(y_test, pred, average="weighted", zero_division=0), 3)),
                "Confusion matrix:", str(confusion_matrix(y_test, pred))]
        if acc > best_acc:
            best_pipe, best_acc, best_name = pipe, acc, name
    out += ["", "Best classifier: " + best_name + " (accuracy " + str(round(best_acc, 3)) + ")"]
    os.makedirs("models", exist_ok=True)
    joblib.dump(best_pipe, CLASSIFIER_FILE)
    out.append("Saved model: " + CLASSIFIER_FILE)

    # evaluate the TF-IDF + cosine recommender (no training needed)
    sample = df.sample(60, random_state=1)
    top1 = top3 = 0
    for _, row in sample.iterrows():
        profile = {"raw_text": row["resume_text"], "skills": extract_skills(row["resume_text"])}
        roles = [r for r, _ in recommend_careers(profile, 3)]
        top1 += roles[0] == row["career"]
        top3 += row["career"] in roles
    out += ["", "== TF-IDF + Cosine Similarity recommender (60 resumes) ==",
            "Top-1 accuracy: " + str(round(top1 / 60, 3)),
            "Top-3 accuracy: " + str(round(top3 / 60, 3))]
    os.makedirs("reports", exist_ok=True)
    with open(REPORT_FILE, "w") as f:
        f.write("\n".join(out))
    print("\n".join(out))
    print("\nSaved:", REPORT_FILE)
    return out


if __name__ == "__main__":
    run_evaluation()
