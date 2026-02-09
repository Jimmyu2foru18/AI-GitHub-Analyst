@echo off
echo Starting AI GitHub Analyst...

if not exist .venv (
    echo Virtual environment not found. Please run setup.bat first.
    pause
    exit /b
)

call .venv\Scripts\activate
streamlit run app.py
