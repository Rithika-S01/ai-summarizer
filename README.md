# AI Text Summarizer

An AI-powered text summarization web app built with Python, Flask, and Hugging Face Transformers.

## Features
- Summarizes any long text using Facebook's BART model
- Shows word count and compression percentage
- Fully local — no API key needed
- Clean responsive web UI

## Tech Stack
- **Backend**: Python, Flask
- **AI Model**: facebook/bart-large-cnn (Hugging Face)
- **Frontend**: HTML, CSS, JavaScript

## Setup
1. Clone the repo and install dependencies:
```bash
   pip install -r requirements.txt
```
2. Run the app:
```bash
   python app.py
```
3. Open `http://localhost:5000` in your browser

> First run downloads the BART model (~1.6GB). Subsequent runs are instant.