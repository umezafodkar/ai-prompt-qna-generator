# AI Prompt QnA Generator

A command-line Python application that generates structured Question and Answer pairs on any topic or prompt using the Google Gemini API (`google-genai`).

## Features
- Accepts custom topics, prompts, difficulty levels (Easy, Medium, Hard), and question counts.
- Uses environment variables (`GEMINI_API_KEY`) for secure API key handling.
- Automatically saves generated Q&A sets to `generated_qna.txt`.

## Setup & Usage
1. Install the required SDK:
   ```bash
   pip install -r requirements.txt
      ```
2. Set your Gemini API key:
   ```powershell
   \$env:GEMINI_API_KEY="your_api_key_here"
   ```
3. Run the generator:
   ```bash
   python ai_qna_generator.py
   ```
