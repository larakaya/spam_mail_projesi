import streamlit as st
import joblib
import re
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords")

model = joblib.load("model/spam_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

def temizle(text):
    text = text.lower()
    text = re.sub(r"\W", " ", text)
    text = re.sub(r"\s+", " ", text)
    stop_words = set(stopwords.words("english"))
    text = " ".join([word for word in text.split() if word not in stop_words])
    return text

def turkce_spam_kontrol(text):
    spam_kelimeler = [
        "kazan", "kazandınız", "tebrikler", "tıkla", "para",
        "ödül", "hediye", "ücretsiz", "kampanya", "1000tl"
    ]

    text = text.lower()

    for kelime in spam_kelimeler:
        if kelime in text:
            return True

    return False

st.title(" Spam Mail Tespit Sistemi")

st.write("Bu sistem girilen mail metninin spam olup olmadığını tahmin eder.")

user_input = st.text_area("Mail metnini gir:")

if st.button("Tahmin Et"):
    if user_input.strip() == "":
        st.warning("Lütfen bir mail metni giriniz.")
    elif turkce_spam_kontrol(user_input):
        st.error(" Bu bir SPAM mail!!!")
    else:
        temiz_metin = temizle(user_input)
        vector = vectorizer.transform([temiz_metin])
        sonuc = model.predict(vector)

        if sonuc[0] == 1:
            st.error(" Bu bir SPAM mail!!!")
        else:
            st.success(" Bu normal bir mail")