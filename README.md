# StudyMate — Simple Offline Assistant

This version does not use an API key or an online AI model. It runs locally with simple Python rules and built-in study content.

## Run it in VS Code

1. Extract this ZIP and open the `StudyMate-Simple` folder in VS Code.
2. Open Terminal → New Terminal.
3. Install Flask:
   ```powershell
   python -m pip install Flask
   ```
4. Start the app:
   ```powershell
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## Features
- Explains a small set of built-in topics.
- Creates short quizzes on supported topics.
- Makes a simple 2-hour study plan.
- Creates basic revision notes by selecting the first sentences from pasted text.

## Important limitation
This is a beginner-friendly, rule-based study assistant, not a generative AI model. It works without an API key or internet connection for its core features. It only knows the topics and quiz questions included in `app.py`. You can add more topics by editing the `TOPICS` and `QUIZZES` dictionaries.
