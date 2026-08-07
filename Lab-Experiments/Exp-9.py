"""
Exp-9.py: Rule-Based POS Tagging Using Regular Expressions
Implements regex rules to assign POS tags to tokenized text.
"""

import nltk
from nltk.tag import RegexpTagger

def demonstrate_regex_pos_tagger():
    print("=== EXP-9: RULE-BASED REGEX POS TAGGING ===\n")

    # Defined Regex Rules for POS Tagging
    patterns = [
        (r'.*ing$', 'VBG'),               # gerunds
        (r'.*ed$', 'VBD'),                # simple past
        (r'.*es$', 'VBZ'),                # 3rd singular present
        (r'.*ould$', 'MD'),               # modals
        (r'.*\'s$', 'NN$'),               # possessive nouns
        (r'.*s$', 'NNS'),                 # plural nouns
        (r'^-?[0-9]+(\.[0-9]+)?$', 'CD'), # cardinal numbers
        (r'.*able$', 'JJ'),               # adjectives
        (r'.*ly$', 'RB'),                 # adverbs
        (r'^(the|a|an)$', 'DT'),          # determiners
        (r'^(and|but|or)$', 'CC'),        # conjunctions
        (r'^(in|on|at|by|with|for)$', 'IN'),# prepositions
        (r'.*', 'NN')                     # default noun
    ]

    regexp_tagger = RegexpTagger(patterns)

    sample_sentence = "The 3 cats were playing happily in the garden with 2 small dogs."
    tokens = nltk.word_tokenize(sample_sentence)
    tagged = regexp_tagger.tag(tokens)

    print("Sample Sentence:", sample_sentence)
    print("\nRule-Based Regex Tagging Results:")
    print(f"{'Token':<15} | {'Assigned Tag':<12}")
    print("-" * 30)

    for word, tag in tagged:
        print(f"{word:<15} | {tag:<12}")

if __name__ == "__main__":
    demonstrate_regex_pos_tagger()
