# AI Assistant with Flask and Gemini

A beginner-friendly Flask web application that uses Google's Gemini API as a personal assistant and email summarizer.

## Features

- Ask Gemini any general question through a web interface
- Summarize email text in 2–3 sentences
- Load API credentials securely from a `.env` file
- Send requests asynchronously using the JavaScript `fetch()` API
- Display Gemini/API errors in the browser instead of JavaScript `undefined` values
- Simple, responsive Flask/Jinja2 frontend

## Tech Stack

- Python
- Flask
- Google Gen AI SDK (`google-genai`)
- python-dotenv
- HTML, CSS, JavaScript
- Google AI Studio Gemini API

## Project Structure

```text
.
├── main.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── .env
├── .gitignore
└── README.md
```

## Possible Improvements

- Chat history stored in browser or database
- Conversation context across turns
- Streaming Gemini responses
- Markdown output rendering
- Loading and cancel states
- Better mobile UI
- Conversation export
- Rate limiting
- Authentication
- Tests for Flask routes
- Docker support

## How It Works
- The browser submits form data with fetch().
- Flask receives the request through /ask or /summarize.
- Flask validates required form fields.
- main.py%20Day-59%20Working%20with%20Flask/AI_Assistant_withFlask-main/AI_Assistant_withFlask-main/main.py) sends the prompt to Gemini using the Google Gen AI SDK.
- Gemini's text response is returned as JSON.
- JavaScript displays the response or an error in the page.

## What I Learned
- Creating Flask routes and handling GET/POST requests
- Rendering HTML templates with Jinja2
- Connecting Flask to the Google Gemini API
- Reading environment variables securely with python-dotenv
- Sending browser requests with fetch() and FormData
- Parsing JSON responses in Flask and JavaScript

