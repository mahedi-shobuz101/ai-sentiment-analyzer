import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="AI Sentiment Analyzer", page_icon="🤖")
st.title("AI Customer Feedback & Sentiment Analyzer")
st.write("যেকোনো রিভিউ বা টেক্সট লিখুন—AI সেটির Sentiment (Positive/Negative) ও Confidence Score দেখাবে।")

@st.cache_resource
def load_model():
    return pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

analyzer = load_model()

text = st.text_area("আপনার টেক্সট দিন:", "This product is really helpful and easy to use!")

if st.button("Analyze Sentiment"):
    if text.strip():
        result = analyzer(text)[0]
        label = result["label"]
        score = round(result["score"] * 100, 2)
        if label == "POSITIVE":
            st.success(f"**Sentiment:** {label} ({score}%)")
        else:
            st.error(f"**Sentiment:** {label} ({score}%)")
    else:
        st.warning("দয়া করে আগে কিছু টেক্সট লিখুন।")
