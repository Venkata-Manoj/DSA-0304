# Q2_TopDown_vs_Earley.py
import nltk
from nltk.parse.recursivedescent import RecursiveDescentParser
from nltk.parse.earleychart import EarleyChartParser

nltk.download('punkt')

# Grammar with left recursion (NP -> NP PP) to stress top-down
grammar = nltk.CFG.fromstring("""
    S -> NP VP
    NP -> NP PP | Det N
    VP -> V NP | V NP PP
    PP -> P NP
    Det -> 'the' | 'a'
    N -> 'dog' | 'cat'
    V -> 'chased'
    P -> 'with'
""")

sentence = "the dog chased a cat".split()
prefix = "the dog chased".split()   # incomplete input

# --- Top-Down (Recursive Descent) ---
rd_parser = RecursiveDescentParser(grammar)
print("=== Top-Down Parser ===")
try:
    list(rd_parser.parse(sentence))
except RecursionError as e:
    print("X Fails on left recursion:", e)

# --- Earley Parser ---
earley_parser = EarleyChartParser(grammar)
print("\n=== Earley Parser (complete sentence) ===")
for tree in earley_parser.parse(sentence):
    print(tree)

# Earley can also parse prefixes and retain chart states
print("\n=== Earley Chart for prefix '{}' ===".format(' '.join(prefix)))
chart = earley_parser.chart_parse(prefix)
# Show a few chart entries (states) to prove partial analysis
# A more informative display:
print("Number of chart entries (states):", chart.num_edges())
print("First 3 states:")
for i, state in enumerate(chart.edges()):
    if i >= 3:
        break
    print(f"  {state}")