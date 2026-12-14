
import os
import re
import json
from dotenv import load_dotenv
from google.oauth2 import service_account
from googleapiclient.discovery import build

load_dotenv(override=True)


def save_to_google_docs(result):

    url = os.getenv("GOOGLE_DOC_URL", "")

    match = re.search(r"/document/d/([^/]+)", url)

    if not match:
        raise ValueError("Invalid Google Doc URL")

    document_id = match.group(1)

    credentials = service_account.Credentials.from_service_account_file(
        "credentials.json",
        scopes=[
            "https://www.googleapis.com/auth/documents"
        ]
    )

    service = build(
        "docs", "v1",
        credentials=credentials
    )

    doc = service.documents().get(
        documentId=document_id
    ).execute()

    start = doc["body"]["content"][-1]["endIndex"] - 1

    text = "\n"
    styles = []

    def add_line(value, style=None):
        nonlocal text

        value = " ".join(value.split())

        a = start + len(text.encode("utf-16-le")) // 2

        text += value + "\n"

        b = start + len(text.encode("utf-16-le")) // 2

        if style == "heading":
            styles.append({
                "updateParagraphStyle": {
                    "range": {
                        "startIndex": a,
                        "endIndex": b
                    },
                    "paragraphStyle": {
                        "namedStyleType": "HEADING_1"
                    },
                    "fields": "namedStyleType"
                }
            })

        elif style == "bullet":
            styles.append({
                "createParagraphBullets": {
                    "range": {
                        "startIndex": a,
                        "endIndex": b
                    },
                    "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE"
                }
            })

    add_line("KEY TAKEAWAYS", "heading")

    for point in result["summary"]:
        add_line(point, "bullet")

    add_line("")
    add_line("MULTIPLE CHOICE QUESTIONS", "heading")

    for i, quiz in enumerate(result["quiz"], 1):

        add_line(
            f"Question {i}: {quiz['question']}",
            "bullet"
        )

        for letter, option in zip("ABCD", quiz["options"]):
            add_line(f"{letter}. {option}")

        add_line("Correct Answer: " + quiz["correct_answer"])
        add_line("Rationale: " + quiz["rationale"])
        add_line("")

    requests = [{
        "insertText": {
            "location": {"index": start},
            "text": text
        }
    }] + styles

    service.documents().batchUpdate(
        documentId=document_id,
        body={"requests": requests}
    ).execute()

    return url


if __name__ == "__main__":

    with open("knowledge.json", encoding="utf-8") as file:
        result = json.load(file)

    link = save_to_google_docs(result)

    print("Google Docs updated successfully!")
    print("Document URL:", link)
