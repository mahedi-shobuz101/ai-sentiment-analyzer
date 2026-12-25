# Final Report: AI Customer Feedback & Sentiment Analyzer

## 1. Problem Solved
Automated sentiment classification for customer reviews, enabling faster feedback monitoring without manual sorting.

## 2. Design Decisions
Streamlit was chosen to keep the frontend and backend unified, fast to deploy, and easy to maintain. Model caching (`@st.cache_resource`) ensures the transformer loads only once, reducing inference latency.

## 3. AI Workflow
1. User enters text via the web interface.
2. Backend validates non-empty input and passes it to the DistilBERT pipeline.
3. Model tokenizes text, computes logits, applies softmax, and returns the predicted label and confidence score.
4. UI renders the color-coded result immediately.

## 4. Results & Conclusion
The system runs smoothly with accurate predictions on standard product/service reviews. Future improvements include multilingual (Bangla) support, CSV batch upload, and sentiment trend charts.
