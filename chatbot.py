# src/chatbot.py
import random
import re
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Very small toy dataset for demo purposes
TRAIN = [
    ('I am feeling sad and down', 'negative'),
    ('I feel happy and excited', 'positive'),
    ('I am stressed about exams', 'negative'),
    ('I am anxious and nervous', 'negative'),
    ('Today I feel good', 'positive')
]

class SimpleSentiment:
    def __init__(self):
        texts = [t for t,_ in TRAIN]
        y = [1 if lbl=='positive' else 0 for _,lbl in TRAIN]
        self.vec = CountVectorizer()
        X = self.vec.fit_transform(texts)
        self.clf = MultinomialNB()
        self.clf.fit(X, y)

    def predict(self, text):
        x = self.vec.transform([text])
        p = self.clf.predict_proba(x)[0]
        label = 'positive' if p[1] > 0.5 else 'negative'
        return label, p[1]

RESPONSES = {
    'positive': [
        "That's great to hear — keep it up! 😊",
        "I'm glad you're feeling good. Remember to take breaks and celebrate small wins."
    ],
    'negative': [
        "I'm sorry you're feeling this way. Try taking a few deep breaths — it can help ground you.",
        "It might help to talk to someone you trust or write down what's bothering you."
    ]
}

def get_response(text):
    sentiment, prob = SimpleSentiment().predict(text)
    resp = random.choice(RESPONSES[sentiment])
    return {'sentiment': sentiment, 'confidence': float(prob), 'response': resp}
