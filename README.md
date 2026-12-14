# YouTube-to-Knowledge Pipeline

## Project Overview
A Full-Stack Intelligent Assistant developed as a
final capstone project for NoQs Digital.

This project converts YouTube videos into structured
knowledge using Artificial Intelligence.

## Features
- Automatic YouTube transcript extraction
- Transcript cleaning and preprocessing
- AI-generated professional key takeaways
- Exactly 5 multiple-choice questions
- Correct answers with rationale
- Structured JSON output
- Automatic Google Docs integration
- Permanent knowledge storage

## Technologies Used
- Python
- Google Gemini API
- YouTube Transcript API
- Google Docs API
- Pydantic
- JSON
- Python-dotenv

## Project Workflow
YouTube URL -> Transcript Extraction -> Text Cleaning
-> AI Summary -> Quiz Generation -> Google Docs

## Installation
pip install -r requirements.txt

## Configuration
Create a .env file containing:

GEMINI_API_KEY=your_api_key
GOOGLE_DOC_URL=your_document_url

Add your Google service account credentials.json
and share the Google Document with the service
account as an Editor.

Do not upload secret credentials to GitHub.

## Run the Project
python main.py

Enter a YouTube video URL when prompted.

## Output
- Cleaned transcript
- Key takeaways
- Five MCQs with answers and rationale
- knowledge.json
- Updated Google Document URL

## Testing Status
All three phases have been tested individually.
End-to-end testing is pending due to a temporary
Gemini API 503 availability error.

## Developer
Ojaswi Choudhary

## Internship
NoQs Digital
AI Engineer Associate Internship
