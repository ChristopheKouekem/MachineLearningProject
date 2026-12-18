import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import make_pipeline
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

URL = r"https?:/{1,2}\S+|www\.\S+"
EMAIL = r"[\w\.\+-]+@[\w-]+(?:\.[\w-]+)+"
PHONE = r"\+?\d[\d \-\(\)]{7,}\d"


def clean(text):
    text = pd.Series([text])
    text = text.str.replace(URL, " <URL> ", regex=True)
    text = text.str.replace(EMAIL, " <EMAIL> ", regex=True)
    text = text.str.replace(PHONE, " <PHONE> ", regex=True)
    return text.str.lower().str.replace(r"[^a-z]+", " ", regex=True).str.strip()


@st.cache_resource
def train_model():
    df = pd.read_csv("emails_features.csv", keep_default_na=False)
    train, test = train_test_split(df, test_size=0.2, stratify=df["label"], random_state=42)
    model = make_pipeline(TfidfVectorizer(stop_words="english"), MultinomialNB())
    model.fit(train["text_clean"], train["label"])
    test = test.copy()
    test["probability"] = model.predict_proba(test["text_clean"])[:, 1]
    return model, test


st.title("Phishing Detection Dashboard")

try:
    model, test = train_model()
except FileNotFoundError:
    st.error("emails_features.csv not found. Run notebooks 01 and 02 first.")
    st.stop()

threshold = st.slider("Alert threshold (phishing probability)", 0.1, 0.9, 0.3, 0.1)

#detection results
st.header("1. Detection results")
st.write(f"Naive Bayes on {len(test):,} test emails that were not used for training.")
pred = (test["probability"] >= threshold).astype(int)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Accuracy", f"{accuracy_score(test['label'], pred):.1%}")
c2.metric("Precision", f"{precision_score(test['label'], pred):.1%}")
c3.metric("Recall", f"{recall_score(test['label'], pred):.1%}")
c4.metric("F1", f"{f1_score(test['label'], pred):.1%}")

#email check
st.header("2. Check an email")
subject = st.text_input("Subject")
body = st.text_area("Email text")

if st.button("Check email"):
    if subject.strip() == "" and body.strip() == "":
        st.warning("Please enter a subject or an email text.")
    else:
        p = model.predict_proba(clean(subject + " " + body))[0, 1]
        if p >= threshold:
            st.error(f"ALERT: this email is probably phishing ({p:.1%})")
        else:
            st.success(f"This email looks legitimate ({p:.1%} phishing)")
