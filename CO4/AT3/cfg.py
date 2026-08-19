# Q1_CFG_vs_Dependency.py
import nltk
import spacy

# Download required NLTK data
nltk.download('punkt')

# --- 1. CFG (Constituency) ---
grammar_cfg = nltk.CFG.fromstring("""
    S -> NP VP
    NP -> Det N | Det N PP
    VP -> V NP | V NP PP
    PP -> P NP
    Det -> 'the' | 'a'
    N -> 'dog' | 'cat' | 'man'
    V -> 'chased' | 'saw'
    P -> 'with'
""")
parser_cfg = nltk.ChartParser(grammar_cfg)
sentence = "the dog chased a cat".split()

print("=== CFG Parse Trees ===")
for tree in parser_cfg.parse(sentence):
    print(tree)
    print()

# --- 2. Dependency Parsing (spaCy) ---
# Download the small English model if not already present
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

doc = nlp("the dog chased a cat")
print("=== Dependency Parse (head -> dependent) ===")
for token in doc:
    print(f"{token.text}  ->  {token.head.text}  ({token.dep_})")