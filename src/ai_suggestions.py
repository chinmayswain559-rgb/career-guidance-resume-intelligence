"""Generative AI integration (Google Gemini or OpenAI). Keys come from environment variables."""
import os
import json
import urllib.request
import urllib.error
from dotenv import load_dotenv

load_dotenv()  # reads the .env file (never uploaded to GitHub)

SYSTEM_RULE = ("You are a careful career coach. Use only facts present in the resume. "
               "Never invent achievements, companies, numbers or skills. "
               "Keep answers short and in simple English.")


def profile_context(profile):
    """Short summary of the candidate used as context in every prompt."""
    return ("Skills: " + ", ".join(profile["skills"]) + "\n"
            "Education: " + profile["education"][:300] + "\n"
            "Projects: " + profile["projects"][:600] + "\n"
            "Experience: " + profile["experience"][:300] + "\n"
            "Certifications: " + profile["certifications"][:200] + "\n"
            "Interests: " + profile["interests"][:200])


def log_output(label, answer):
    """Save each AI answer to reports/ai_outputs.txt (used in the README and report)."""
    os.makedirs("reports", exist_ok=True)
    with open(os.path.join("reports", "ai_outputs.txt"), "a", encoding="utf-8") as f:
        f.write("### " + label + "\n" + answer + "\n\n")


def ask_ai(prompt, label="AI request"):
    """Send a prompt to the AI API and return the answer text. Raises RuntimeError on problems."""
    gemini = os.getenv("GEMINI_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    if not gemini and not openai_key:
        raise RuntimeError("No API key found. Copy .env.example to .env and add GEMINI_API_KEY or OPENAI_API_KEY.")
    full = SYSTEM_RULE + "\n\n" + prompt
    try:
        if gemini:
            model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
            url = "https://generativelanguage.googleapis.com/v1beta/models/" + model + ":generateContent"
            body = json.dumps({"contents": [{"parts": [{"text": full}]}]}).encode()
            req = urllib.request.Request(url, data=body, headers={
                "Content-Type": "application/json", "x-goog-api-key": gemini})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = json.loads(r.read())
            answer = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            log_output(label, answer)
            return answer
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        body = json.dumps({"model": model, "messages": [
            {"role": "system", "content": SYSTEM_RULE}, {"role": "user", "content": prompt}]}).encode()
        req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=body, headers={
            "Content-Type": "application/json", "Authorization": "Bearer " + openai_key})
        with urllib.request.urlopen(req, timeout=40) as r:
            data = json.loads(r.read())
        answer = data["choices"][0]["message"]["content"].strip()
        log_output(label, answer)
        return answer
    except urllib.error.HTTPError as e:
        raise RuntimeError("AI service error " + str(e.code) + ". Check your API key, model name and quota.")
    except Exception as e:
        raise RuntimeError("AI request failed: " + str(e))


def improve_resume(profile):
    return ask_ai("Suggest 5 professional improvements for this resume.\n\n" + profile_context(profile), "Resume improvement suggestions")


def rewrite_projects(profile):
    return ask_ai("Rewrite each project description below in a professional way. "
                  "Do not add achievements, numbers or tools that are not already written.\n\n"
                  + profile["projects"], "Rewritten project descriptions")


def professional_summary(profile):
    return ask_ai("Write a 3 sentence professional summary for this candidate.\n\n" + profile_context(profile), "Professional summary")


def skills_to_learn(profile, target_role):
    return ask_ai("The candidate wants to become: " + target_role + ". Recommend 5 skills to learn next "
                  "and why.\n\n" + profile_context(profile), "Skills to learn")


def learning_roadmap(profile, target_role):
    return ask_ai("Create a 3 month week-by-week learning roadmap to become: " + target_role
                  + ". Start from the candidate's current skills.\n\n" + profile_context(profile), "Learning roadmap")


def answer_question(profile, question, history=None):
    past = ""
    for q, a in (history or [])[-3:]:
        past += "Q: " + q + "\nA: " + a + "\n"
    return ask_ai("Candidate profile:\n" + profile_context(profile) + "\n\nEarlier chat:\n" + past
                  + "\nQuestion: " + question, "Chatbot Q: " + question)
