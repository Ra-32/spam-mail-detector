import streamlit as st
import joblib
import re
import string
import nltk

from nltk.corpus import stopwords

# Download stopwords
nltk.download("stopwords")

stop_words = set(stopwords.words("english"))

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# -----------------------------
# Text Cleaning
# -----------------------------
def preprocess(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(
    page_title="Spam Mail Detector",
    page_icon="📧"
)

st.title("📧 Spam Mail Detector")

st.write(
    "Enter an SMS or email message below and click **Predict**."
)

message = st.text_area(
    "Enter Message",
    height=180
)

if st.button("Predict"):

    if message.strip() == "":
        st.warning("Please enter a message.")
    else:
        cleaned = preprocess(message)

        vector = vectorizer.transform([cleaned])

        prediction = model.predict(vector)[0]

        if prediction == 1:
            st.error("🚨 Spam Message")
        else:
            st.success("✅ Ham (Not Spam)")

st.sidebar.title("About")

st.sidebar.info(
"""
Algorithm:
Naive Bayes

Feature Extraction:
TF-IDF

Dataset:
SMS Spam Collection

Classes:
Spam / Ham
"""
)