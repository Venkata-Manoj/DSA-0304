# Q3_Ambiguity_CFG_PCFG_Neural.py
import nltk
import spacy

nltk.download('punkt')

# --- 1. CFG (all parses) ---
cfg_grammar = nltk.CFG.fromstring("""
    S -> NP VP
    NP -> Det N | Det N PP | 'she'
    VP -> V NP | V NP PP
    PP -> P NP
    Det -> 'the' | 'a'
    N -> 'man' | 'telescope'
    V -> 'saw'
    P -> 'with'
""")
sentence = "she saw the man with a telescope".split()

cfg_parser = nltk.ChartParser(cfg_grammar)
parses = list(cfg_parser.parse(sentence))
print(f"=== CFG: {len(parses)} possible parses ===")
for i, tree in enumerate(parses):
    print(f"Parse {i+1}: {tree}")

# --- 2. PCFG (probabilistic ranking) ---
pcfg_grammar = nltk.PCFG.fromstring("""
    S -> NP VP [1.0]
    NP -> Det N [0.4] | Det N PP [0.4] | 'she' [0.2]
    VP -> V NP [0.6] | V NP PP [0.4]
    PP -> P NP [1.0]
    Det -> 'the' [0.5] | 'a' [0.5]
    N -> 'man' [0.6] | 'telescope' [0.4]
    V -> 'saw' [1.0]
    P -> 'with' [1.0]
""")
viterbi_parser = nltk.ViterbiParser(pcfg_grammar)
best = list(viterbi_parser.parse(sentence))
if best:
    print(f"\n=== PCFG: best parse (prob = {best[0].prob():.4f}) ===")
    print(best[0])

# --- 3. Neural dependency parsing (spaCy with transformer) ---
# Use the large transformer-based model for better attachment decisions
try:
    nlp = spacy.load("en_core_web_trf")
    model_name = "Transformer (en_core_web_trf)"
except OSError:
    try:
        nlp = spacy.load("en_core_web_sm")
        model_name = "Small English (en_core_web_sm - fallback)"
    except OSError:
        spacy.cli.download("en_core_web_sm")
        nlp = spacy.load("en_core_web_sm")
        model_name = "Small English (en_core_web_sm - fallback)"

doc = nlp("She saw the man with a telescope.")
print(f"\n=== Neural ({model_name}) Dependency Parse ===")
for token in doc:
    print(f"{token.text}  ->  {token.head.text}  ({token.dep_})")

# Show attachment of 'telescope'
with_token = next((t for t in doc if t.text.lower() == 'with'), None)
attachment = with_token.head.text if with_token else doc[3].head.text
print(f"\nNeural model attaches 'with a telescope' to: {attachment}")