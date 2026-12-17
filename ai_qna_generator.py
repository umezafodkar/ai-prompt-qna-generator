import os
from google import genai
from google.genai import types

def generate_qna(topic_prompt, num_questions=5, difficulty="Medium"):
    # Automatically reads GEMINI_API_KEY from your environment variables
    client = genai.Client()

    system_rules = (
        "You are an expert educator and interviewer. Generate clear, well-structured "
        "Question and Answer pairs based on the user's topic. Format each item strictly as:\n"
        "Q1: [Question]\nA1: [Concise Answer]\n"
    )

    user_request = (
        f"Generate {num_questions} {difficulty}-level Q&A pairs about: {topic_prompt}"
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_request,
            config=types.GenerateContentConfig(
                system_instruction=system_rules,
                temperature=0.7,
            ),
        )
        return response.text
    except Exception as e:
        return f"API Error: {e}"

def save_to_file(topic, content):
    filename = "generated_qna.txt"
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"\n=== Topic: {topic} ===\n")
        f.write(content + "\n")
    print(f"Saved output to {filename}")

def main():
    if not os.getenv("GEMINI_API_KEY"):
        print("Error: GEMINI_API_KEY environment variable is not set.")
        return

    print("=== AI Prompt QnA Generator ===")
    topic = input("Enter a topic or prompt (e.g., Python OOP, Tech YouTube Script): ").strip()
    if not topic:
        print("Topic cannot be empty.")
        return

    difficulty = input("Difficulty (Easy / Medium / Hard) [default: Medium]: ").strip() or "Medium"
    count_input = input("Number of questions [default: 5]: ").strip()
    num_questions = int(count_input) if count_input.isdigit() else 5

    print("\nGenerating Q&A...\n")
    result = generate_qna(topic, num_questions, difficulty)
    print(result)

    save_choice = input("\nSave these Q&As to generated_qna.txt? (y/n): ").strip().lower()
    if save_choice == "y":
        save_to_file(topic, result)

if __name__ == "__main__":
    main()
