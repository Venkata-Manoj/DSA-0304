import nltk
from nltk import CFG
from nltk.parse import RecursiveDescentParser, EarleyChartParser

# --------------------------------------------------------------
# a) Grammar showing ambiguity
# --------------------------------------------------------------
grammar = CFG.fromstring("""
    S -> VP
    VP -> V NP PP
    VP -> V NP
    NP -> Det N
    NP -> Det N PP
    PP -> P NP
    V -> 'Book'
    Det -> 'a'
    N -> 'flight' | 'seat'
    P -> 'to' | 'with'
""")

sentence = "Book a flight to Delhi with a window seat".split()
# 'Delhi' and 'window' are not in grammar, so we replace with generic tokens.
sentence = "Book a flight to Delhi with a window seat".replace("Delhi", "city").replace("window", "type").split()
# But to keep the grammar simple, we'll just use "Book a flight to Delhi with a seat" but we need "Delhi" as N? We'll modify.
# Better: define N -> 'Delhi' | 'seat' etc.
# Let's create a grammar that covers the example exactly.

grammar2 = CFG.fromstring("""
    S -> VP
    VP -> V NP PP PP
    VP -> V NP PP
    VP -> V NP
    NP -> Det N
    NP -> Det N PP
    NP -> N
    NP -> N PP
    PP -> P NP
    V -> 'Book'
    Det -> 'a'
    N -> 'flight' | 'Delhi' | 'seat'
    P -> 'to' | 'with'
""")
sentence2 = "Book a flight to Delhi with a seat".split()

# --------------------------------------------------------------
# Top-Down Parsing (RecursiveDescentParser)
# --------------------------------------------------------------
print("=== Top-Down Parsing (RecursiveDescent) ===")
rd_parser = RecursiveDescentParser(grammar2)
try:
    for tree in rd_parser.parse(sentence2):
        tree.pretty_print()
    # It may find multiple parses but can get stuck with left recursion if grammar had it.
    # Our grammar has no left recursion, but top-down can still backtrack.
    print("Number of parses found by top-down:", len(list(rd_parser.parse(sentence2))))
except RecursionError:
    print("RecursionError – top-down parser cannot handle left recursion.\n")

# --------------------------------------------------------------
# Earley Parsing (handles ambiguity and partial input)
# --------------------------------------------------------------
print("=== Earley Parsing ===")
earley_parser = EarleyChartParser(grammar2)
parses = list(earley_parser.parse(sentence2))
print(f"Number of parses found by Earley: {len(parses)}")
for i, tree in enumerate(parses):
    print(f"Parse {i+1}:")
    tree.pretty_print()

# Partial input example
partial = "Book a flight".split()
print("Partial input:", " ".join(partial))
partial_parses = list(earley_parser.parse(partial))
print(f"Earley can parse partial input and produces {len(partial_parses)} parses (predictions).")
for tree in partial_parses:
    tree.pretty_print()
# Earley returns completed parses; it can also give incremental states (not shown here).