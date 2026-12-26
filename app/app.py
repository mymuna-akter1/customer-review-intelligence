from pathlib import Path
import re
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Review intelligence — Health & Personal Care", layout="wide")

ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT / "models"
REPORTS_DIR = ROOT / "reports"

TOPIC_NAMES = {
    0: "Waste of money / not worth it",
    1: "Did not work at all",
    2: "General disappointment, poor quality and returns",
    3: "Stopped working after weeks or months",
    4: "Subjective dislike / bad smell or taste",
    5: "Broke immediately / on first use",
    6: "Damages or doesn't work on hair",
    7: "Much smaller than expected / does not fit",
}

@st.cache_resource
def load_models():
    sent = joblib.load(MODELS_DIR / "sentiment.joblib")
    nmf_bundle = joblib.load(MODELS_DIR / "nmf_k8.joblib")
    return sent, nmf_bundle

@st.cache_data
def load_monthly_share():
    return pd.read_csv(REPORTS_DIR / "topic_monthly_share.csv")

def clean_for_topics(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&\w+;", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

sent_model, nmf_bundle = load_models()
vec = nmf_bundle["vectorizer"]
nmf = nmf_bundle["nmf"]
terms = vec.get_feature_names_out()

st.title("Customer review intelligence — Health & Personal Care")
st.caption("Sentiment model + NMF topics trained on Amazon Reviews 2023 (Health & Personal Care).")

tab1, tab2 = st.tabs(["Score a review", "Topic explorer"])

with tab1:
    st.subheader("Paste a review")
    review_text = st.text_area(
        "Review text",
        height=160,
        placeholder="Paste an English review here to get the probability that it is negative and its strongest complaint topic...",
    )
    if review_text and review_text.strip():
        p_neg = float(sent_model.predict_proba([review_text])[0, 1])
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Probability the review is negative (1–2★)", f"{p_neg:.0%}")
            if p_neg >= 0.5:
                st.warning("Model predicts: NEGATIVE")
            else:
                st.success("Model predicts: POSITIVE")

        cleaned = clean_for_topics(review_text)
        X_new = vec.transform([cleaned])
        W_new = nmf.transform(X_new)
        topic_idx = int(np.argmax(W_new[0]))
        topic_weight = float(W_new[0][topic_idx])
        comp = nmf.components_[topic_idx]
        top_idx = comp.argsort()[-8:][::-1]
        top_words = ", ".join(terms[top_idx])

        with col2:
            st.metric("Strongest negative-review topic", TOPIC_NAMES.get(topic_idx, f"Topic {topic_idx}"))
            st.write(f"Topic weight: `{topic_weight:.3f}`")
            st.write(f"Top words: {top_words}")

        st.info(
            "Note: topics were discovered on negative (1–2★) reviews only. "
            "If the review is positive, the topic shown is just its closest negative topic."
        )

with tab2:
    st.subheader("Monthly share of negative-review topics (3-month rolling average)")
    share_df = load_monthly_share()
    pivot = share_df.pivot(index="month", columns="topic", values="share_pct").sort_index()
    st.line_chart(pivot)
    st.caption("Only months with at least 30 negative reviews are included. Rows: topic share in %.")
    with st.expander("Show underlying table"):
        st.dataframe(share_df, width="stretch")