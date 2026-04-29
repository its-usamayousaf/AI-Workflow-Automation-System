from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

class EmailClassifier:
    def __init__(self):
        texts = [
            "I need information about your services",
            "I am unhappy with your product",
            "Great service, thank you",
            "Can you provide pricing details",
            "This is very bad experience",
            "I really like your service"
        ]

        labels = [
            "Inquiry",
            "Complaint",
            "Feedback",
            "Inquiry",
            "Complaint",
            "Feedback"
        ]

        self.vectorizer = TfidfVectorizer(stop_words='english')
        X = self.vectorizer.fit_transform(texts)

        self.model = LogisticRegression()
        self.model.fit(X, labels)

    def predict(self, text):
        vec = self.vectorizer.transform([text])
        return self.model.predict(vec)[0]