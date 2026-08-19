"""
Exp-14.py: Subject-Verb Agreement Checker based on CFG Rules
Checks sentence grammatical agreement (singular vs plural).
"""

from nltk.grammar import FeatureGrammar
from nltk.parse.featurechart import FeatureChartParser

def demonstrate_agreement_checker():
    print("=== EXP-14: SENTENCE AGREEMENT CHECKER (CFG RULES) ===\n")

    # Feature-based CFG enforcing Subject-Verb Number Agreement
    grammar_spec = """
        S -> NP[NUM=?n] VP[NUM=?n]
        NP[NUM=?n] -> Det[NUM=?n] N[NUM=?n]
        VP[NUM=?n] -> V[NUM=?n] NP
        VP[NUM=?n] -> V[NUM=?n]

        Det[NUM='sg'] -> 'the' | 'a' | 'this'
        Det[NUM='pl'] -> 'the' | 'these' | 'those'

        N[NUM='sg'] -> 'cat' | 'dog' | 'boy'
        N[NUM='pl'] -> 'cats' | 'dogs' | 'boys'

        V[NUM='sg'] -> 'sleeps' | 'runs' | 'barks'
        V[NUM='pl'] -> 'sleep' | 'run' | 'bark'
    """

    feature_grammar = FeatureGrammar.fromstring(grammar_spec)
    parser = FeatureChartParser(feature_grammar)

    test_sentences = [
        "this cat sleeps",     # Singular-Singular (Valid)
        "these cats sleep",    # Plural-Plural (Valid)
        "this cat sleep",      # Agreement Mismatch (Invalid)
        "these cats sleeps",   # Agreement Mismatch (Invalid)
        "the dog barks"        # Singular-Singular (Valid)
    ]

    for sentence in test_sentences:
        tokens = sentence.split()
        trees = list(parser.parse(tokens))
        is_grammatical = len(trees) > 0

        status = "VALID (Agreement Verified)" if is_grammatical else "INVALID (Agreement Error)"
        print(f"Sentence: '{sentence:<20}' -> Status: {status}")

if __name__ == "__main__":
    demonstrate_agreement_checker()
