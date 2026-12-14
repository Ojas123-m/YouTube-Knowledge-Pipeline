
import json
from transcript import get_transcript
from ai_engine import generate_knowledge
from google_docs import save_to_google_docs

print("YouTube AI Knowledge Assistant")
print("--------------------------------")

url = input("Enter YouTube Video URL: ")

try:
    print("\nStep 1: Extracting transcript...")

    transcript = get_transcript(url)

    with open("transcript.txt", "w",
              encoding="utf-8") as file:
        file.write(transcript)

    print("Transcript extracted successfully!")

    print("\nStep 2: Generating Summary and Quiz...")

    result = generate_knowledge(transcript)

    print("\n===== KEY TAKEAWAYS =====")

    for point in result["summary"]:
        print("-", point)

    print("\n===== QUIZ =====")

    for i, quiz in enumerate(result["quiz"], 1):

        print(f"\nQuestion {i}: {quiz['question']}")

        for letter, option in zip(
            "ABCD", quiz["options"]
        ):
            print(f"{letter}. {option}")

        print("Correct Answer:", quiz["correct_answer"])
        print("Rationale:", quiz["rationale"])

    with open("knowledge.json", "w",
              encoding="utf-8") as file:
        json.dump(result, file, indent=4,
                  ensure_ascii=False)

    print("\nKnowledge saved successfully!")

    print("\nStep 3: Saving to Google Docs...")

    document_url = save_to_google_docs(result)

    print("\nPROJECT COMPLETED SUCCESSFULLY!")
    print("Google Document URL:", document_url)

except Exception as e:
    print("Error:", e)
