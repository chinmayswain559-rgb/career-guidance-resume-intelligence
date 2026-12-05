"""AI-Powered Career Guidance and Resume Intelligence System (command-line app)."""
import os
from src.resume_parser import extract_text_from_pdf, read_text_file
from src.skill_extraction import extract_profile
from src.career_recommendation import recommend_careers, classifier_prediction, load_roles
from src.job_matching import match_job, skill_gap_report
from src import ai_suggestions as ai
from src.chatbot import run_chatbot
from src.model_evaluation import run_evaluation


def show_profile(profile):
    print("\n===== Extracted Resume Information =====")
    print("Name           :", profile["name"])
    print("Email          :", profile["email"] or "not found")
    print("Degrees        :", ", ".join(profile["degrees"]) or "not found")
    print("Education      :", profile["education"] or "not found")
    print("Skills         :", ", ".join(profile["skills"]) or "none")
    print("Certifications :", profile["certifications"] or "not found")
    print("Projects       :", profile["projects"] or "not found")
    print("Experience     :", profile["experience"] or "not found")
    print("Interests      :", profile["interests"] or "not found")


def load_resume():
    path = input("Resume PDF path: ").strip().strip('"')
    try:
        text = extract_text_from_pdf(path)
    except ValueError as e:
        print("Error:", e)
        return None
    profile = extract_profile(text)
    show_profile(profile)
    return profile


def career_menu(profile):
    print("\n===== Career Recommendations (TF-IDF + Cosine Similarity) =====")
    top = recommend_careers(profile)
    for i, (role, score) in enumerate(top, 1):
        print(str(i) + ".", role, "-", str(score) + "% match")
    ml = classifier_prediction(profile)
    if ml:
        print("ML classifier prediction:", ml)
    return top[0][0]


def job_menu(profile):
    choice = input("Job description from (1) text file or (2) typing? ").strip()
    try:
        if choice == "1":
            job_text = read_text_file(input("Path to .txt file: ").strip())
        else:
            job_text = input("Paste the job description in one line: ")
        print("\n" + skill_gap_report(match_job(profile, job_text)))
    except ValueError as e:
        print("Error:", e)


def ai_menu(profile, target):
    options = {
        "1": ("Resume improvement suggestions", lambda: ai.improve_resume(profile)),
        "2": ("Rewrite project descriptions", lambda: ai.rewrite_projects(profile)),
        "3": ("Professional summary", lambda: ai.professional_summary(profile)),
        "4": ("Skills to learn", lambda: ai.skills_to_learn(profile, target)),
        "5": ("Learning roadmap", lambda: ai.learning_roadmap(profile, target)),
    }
    print("\nAI Assistant (target career: " + target + ")")
    for k, (name, _) in options.items():
        print(k + ".", name)
    choice = input("Choose 1-5: ").strip()
    if choice not in options:
        print("Invalid choice.")
        return
    try:
        print("\n" + options[choice][1]())
    except RuntimeError as e:
        print("AI error:", e)


def main():
    profile, target = None, "Software Engineer"
    while True:
        print("\n=== AI-Powered Career Guidance and Resume Intelligence System ===")
        print("1. Upload resume (PDF)")
        print("2. Show extracted information")
        print("3. Career recommendations")
        print("4. Job description matching and skill-gap report")
        print("5. AI resume and career assistant")
        print("6. Career chatbot")
        print("7. Run model evaluation")
        print("8. Exit")
        choice = input("Choose 1-8: ").strip()
        if choice == "8":
            print("Goodbye!")
            break
        if choice == "7":
            run_evaluation()
        elif choice == "1":
            profile = load_resume() or profile
            if profile:
                target = recommend_careers(profile, 1)[0][0]
        elif choice in ("2", "3", "4", "5", "6"):
            if not profile:
                print("Please upload a resume first (option 1).")
            elif choice == "2":
                show_profile(profile)
            elif choice == "3":
                target = career_menu(profile)
            elif choice == "4":
                job_menu(profile)
            elif choice == "5":
                ai_menu(profile, target)
            else:
                run_chatbot(profile)
        else:
            print("Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()
