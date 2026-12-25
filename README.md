# AI Customer Feedback & Sentiment Analyzer

A lightweight full-stack AI web application that analyzes customer reviews and predicts sentiment (Positive/Negative) with a confidence score.

## Tech Stack
- **Frontend:** Streamlit Web UI
- **Backend:** Python server-side inference pipeline
- **AI/ML Model:** `distilbert-base-uncased-finetuned-sst-2-english` (Hugging Face Transformers)
- **Deployment:** Streamlit Community Cloud / Hugging Face Spaces

## Setup Instructions
```bash
git clone [https://github.com/YOUR_USERNAME/ai-sentiment-analyzer.git](https://github.com/YOUR_USERNAME/ai-sentiment-analyzer.git)
cd ai-sentiment-analyzer
pip install -r requirements.txt
streamlit run app.py
