import pandas as pd
import re
import nltk
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib

nltk.download('stopwords')
from nltk.corpus import stopwords

# veri yükleme
df = pd.read_csv("veri/spam.csv", encoding='latin-1')

# gereksiz sütunları sil
df = df[['v1', 'v2']]
df.columns = ['label', 'text']

# label'ı sayıya çevir
df['label'] = df['label'].map({'ham': 0, 'spam': 1})

# metin temizleme
def temizle(text):
    text = text.lower()
    text = re.sub(r'\W', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    stop_words = set(stopwords.words('english'))
    text = " ".join([word for word in text.split() if word not in stop_words])
    return text

df['text'] = df['text'].apply(temizle)

# train-test ayır
X_train, X_test, y_train, y_test = train_test_split(
    df['text'], df['label'], test_size=0.2, random_state=42
)

# TF-IDF
vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# model
model = LogisticRegression()
model.fit(X_train_vec, y_train)

# tahmin
y_pred = model.predict(X_test_vec)

# sonuç
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# modeli kaydet
joblib.dump(model, "model/spam_model.pkl")
joblib.dump(vectorizer, "model/vectorizer.pkl")

print("Model kaydedildi!")