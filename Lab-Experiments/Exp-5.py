"""
Exp-5.py: Porter Stemmer Algorithm
Demonstrates word stemming using NLTK's Porter Stemmer algorithm.
"""

from nltk.stem import PorterStemmer

def demonstrate_porter_stemmer():
    print("=== EXP-5: PORTER STEMMER ALGORITHM ===\n")

    porter = PorterStemmer()

    word_list = [
        "connect", "connection", "connections", "connected", "connecting",
        "connective", "friend", "friendship", "friends", "friendly",
        "study", "studies", "studying", "studied",
        "trouble", "troubled", "troublesome",
        "organization", "organize", "organizing"
    ]

    print("Word Stemming Results using NLTK PorterStemmer:\n")
    print(f"{'Original Word':<20} | {'Stemmed Output':<20}")
    print("-" * 43)

    for word in word_list:
        stemmed = porter.stem(word)
        print(f"{word:<20} | {stemmed:<20}")

    sample_sentence = "The runner ran quickly because he was running late in the competition."
    print("\nSample Sentence Stemming:")
    print("Original :", sample_sentence)
    stemmed_words = [porter.stem(w) for w in sample_sentence.split()]
    print("Stemmed  :", " ".join(stemmed_words))

if __name__ == "__main__":
    demonstrate_porter_stemmer()
