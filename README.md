# AI GitHub Analyst

A mini-project to search, analyze, and automate GitHub repository interactions using AI Agents (DSPy).

## Goal

To understand Code, ML, Neural Networks, RAG, DSPy, LLM, and Agents by building an agent that does exactly those things.

## Features

1.  **Search**: Finds repos using natural language queries.
2.  **Analyze**: Summarizes repos using LLMs and RAG.
3.  **Install**: Automates cloning and setup.
4.  **Quality**: Uses `ruff` for linting (CodeRabbit style).

## Usage

1.  Install dependencies: `pip install -r requirements.txt`
2.  Run the app: `streamlit run app.py`

## CodeRabbit / Quality Control

To ensure high-quality code and reduce hallucinations:

- We use **DSPy** to optimize prompts programmatically.
- We use **Ruff** for fast linting. Run `ruff check .` to verify code quality.
- If you push this to GitHub, install the **CodeRabbit** GitHub App for automated PR reviews.
