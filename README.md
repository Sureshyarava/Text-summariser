# Text Summariser

A simple web application to summarize text using OpenAI's GPT models. The backend is built with Flask, and the frontend uses Streamlit.

## Features
- Upload `.txt` or `.json` files for summarization.
- Uses OpenAI API for generating summaries.
- Streamlit frontend for easy file upload and summary display.

## Assumptions
- Only `.txt` and `.json` files are supported for summarization.
- For `.json` files, the app looks for a `text` field. If not found, it summarizes the entire JSON as a string.
- The OpenAI API key must be provided via a `.env` file or environment variable.

## Setup Instructions

### 1. Clone the repository
```
git clone <repo-url>
cd Text-summariser
```

### 2. Install dependencies
```
pip install -r requirements.txt
```

### 3. Set up your OpenAI API key
- Copy `.env.example` to `.env`:
  ```
  cp .env.example .env
  ```
- Edit `.env` and add your OpenAI API key:
  ```
  OPENAI_API_KEY=your_openai_token_here
  ```

### 4. Run the Flask backend
```
python app.py
```
- The backend will start at `http://localhost:5000`.

### 5. Run the Streamlit frontend
Open a new terminal and run:
```
streamlit run streamlit_app.py
```
- The frontend will be available at `http://localhost:8501`.

## Usage
1. Open the Streamlit app in your browser.
2. Upload a `.txt` or `.json` file.
3. Click the **Summarize** button (enabled after upload).
4. View the summary or any error messages on the page.

## Notes
- Only `.txt` and `.json` files are accepted. Other file types will be rejected.
- The backend and frontend must both be running for the app to work.
- Make sure your OpenAI API key is valid and has sufficient quota.

## Troubleshooting
- If you see `streamlit: command not found`, install it with `pip install streamlit`.
- If you see OpenAI API errors, check your API key and internet connection.
- For environment variable issues, ensure your `.env` file is present and correct.

