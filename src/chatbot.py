"""Interactive command-line career chatbot that uses the resume profile as context."""
from src.ai_suggestions import answer_question


def run_chatbot(profile):
    print("\nCareer Chatbot. Ask about careers, skills or your resume. Type 'exit' to go back.")
    history = []
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in ("exit", "quit", "back"):
            break
        if not question:
            continue
        try:
            answer = answer_question(profile, question, history)
        except RuntimeError as e:
            print("Bot: Sorry,", e)
            continue
        history.append((question, answer))
        print("Bot:", answer)
