import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string

class NLPProcessor:
    def __init__(self):
        """
        Initializes NLTK by downloading necessary datasets.
        """
        try:
            nltk.download('punkt', quiet=True)
            nltk.download('punkt_tab', quiet=True)
            nltk.download('stopwords', quiet=True)
        except Exception as e:
            print(f"Error downloading NLTK data: {e}")

    def tokenize(self, text):
        """
        Tokenizes text into words.
        """
        return word_tokenize(text)

    def get_keywords(self, text):
        """
        Extracts keywords from text by removing stopwords and punctuation.
        """
        tokens = self.tokenize(text.lower())
        stop_words = set(stopwords.words('english'))
        keywords = [
            word for word in tokens 
            if word not in stop_words and word not in string.punctuation and word.isalnum()
        ]
        return keywords

if __name__ == "__main__":
    # Quick test
    nlp = NLPProcessor()
    sample = "I want to cook a delicious Chicken Biryani with rice and spices!"
    tokens = nlp.tokenize(sample)
    keywords = nlp.get_keywords(sample)
    print(f"Tokens: {tokens}")
    print(f"Keywords: {keywords}")
