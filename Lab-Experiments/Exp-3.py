"""
Exp-3.py: Morphological Analysis using NLTK
Demonstrates tokenization, stemming, lemmatization, and affixes analysis.
"""

from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

def demonstrate_morphological_analysis():
    print("=== EXP-3: MORPHOLOGICAL ANALYSIS USING NLTK ===\n")
    
    sample_text = "The computational linguists are analyzing morphological structures of sentences happily."
    print("Sample Sentence:", sample_text)

    # 1. Tokenization
    tokens = word_tokenize(sample_text)
    print("\n1. Tokenization:")
    print(tokens)

    # 2. Stemming vs Lemmatization
    stemmer = PorterStemmer()
    lemmatizer = WordNetLemmatizer()

    print("\n2. Morphological Breakdowns (Word | Stemmed | Lemmatized):")
    print(f"{'Original':<20} | {'Porter Stem':<20} | {'WordNet Lemma':<20}")
    print("-" * 66)
    
    for token in tokens:
        if token.isalpha():
            stem = stemmer.stem(token)
            # Lemmatize as verb if ends in 'ing' or 'ed', else default noun
            pos = 'v' if token.endswith(('ing', 'ed', 'es')) else 'n'
            lemma = lemmatizer.lemmatize(token.lower(), pos=pos)
            print(f"{token:<20} | {stem:<20} | {lemma:<20}")

    # 3. Simple Prefix/Suffix Decomposition
    prefixes = ['un', 'dis', 're', 'pre', 'in', 'im', 'comput']
    suffixes = ['ing', 'ly', 'ed', 's', 'es', 'tion', 'al', 'ment', 'ers', 'ists']

    sample_words = ["computational", "analyzing", "happily", "structures", "unhappy"]
    print("\n3. Prefix/Suffix Decomposition:")
    for word in sample_words:
        found_prefix = [p for p in prefixes if word.startswith(p)]
        found_suffix = [s for s in suffixes if word.endswith(s)]
        print(f"Word: '{word}' -> Prefixes: {found_prefix or 'None'}, Suffixes: {found_suffix or 'None'}")

if __name__ == "__main__":
    demonstrate_morphological_analysis()
