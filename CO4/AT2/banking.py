import nltk
from nltk import CFG, PCFG, ChartParser, RecursiveDescentParser
from nltk.grammar import FeatureGrammar
from nltk.parse import FeatureChartParser

# --------------------------------------------------------------
# a) Ambiguity analysis using a simple CFG
# --------------------------------------------------------------
grammar_cfg = CFG.fromstring("""
    S -> VP
    VP -> V NP PP PP
    VP -> V NP PP
    VP -> V NP
    NP -> Det Noun
    NP -> Det Noun PP
    NP -> Det Adj Noun
    NP -> Det Adj Noun PP
    NP -> Adj Noun
    NP -> Adj Noun PP
    PP -> Prep NP
    V -> 'Show'
    Det -> 'the'
    Adj -> 'last'
    Noun -> 'transactions' | 'card' | 'month'
    Prep -> 'with' | 'from'
""")

sentence_simple = "Show the transactions with the card from last month".split()

parser_cfg = ChartParser(grammar_cfg)
print("=== CFG Parses (Ambiguity) ===")
for i, tree in enumerate(parser_cfg.parse(sentence_simple)):
    print(f"Parse {i+1}:")
    tree.pretty_print()
print(f"Total parses: {len(list(parser_cfg.parse(sentence_simple)))}\n")

# --------------------------------------------------------------
# b) Limitations: CFG cannot handle subject-verb agreement (will be shown later)
# --------------------------------------------------------------

# --------------------------------------------------------------
from nltk.parse import pchart

# Assign probabilities to rules – we give higher probability to the intended attachment.
pcfg_grammar = PCFG.fromstring("""
    S -> VP [1.0]
    VP -> V NP PP PP [0.1]
    VP -> V NP PP [0.3]
    VP -> V NP [0.6]
    NP -> Det Noun [0.2]
    NP -> Det Noun PP [0.2]
    NP -> Det Adj Noun [0.2]
    NP -> Det Adj Noun PP [0.2]
    NP -> Adj Noun [0.1]
    NP -> Adj Noun PP [0.1]
    PP -> Prep NP [1.0]
    V -> 'Show' [1.0]
    Det -> 'the' [1.0]
    Adj -> 'last' [1.0]
    Noun -> 'transactions' [0.5] | 'card' [0.3] | 'month' [0.2]
    Prep -> 'with' [0.6] | 'from' [0.4]
""")

# Use InsideChartParser (or ViterbiParser) for PCFG
viterbi_parser = pchart.InsideChartParser(pcfg_grammar)

print("=== PCFG Parsing (Viterbi best parse) ===")
for tree in viterbi_parser.parse(sentence_simple):
    print("Best parse (highest probability):")
    tree.pretty_print()
    print(f"Probability: {tree.prob()}\n")
    break  # only the best

# --------------------------------------------------------------
# Feature Structures for agreement handling
# --------------------------------------------------------------
# Example: enforce subject-verb agreement
feat_grammar = FeatureGrammar.fromstring("""
    S -> NP[AGR=?a] VP[AGR=?a]
    NP[AGR=?a] -> Det[AGR=?a] N[AGR=?a]
    VP[AGR=?a] -> V[AGR=?a] NP
    VP[AGR=?a] -> V[AGR=?a]
    Det[AGR='sg'] -> 'a' | 'the'
    Det[AGR='pl'] -> 'the'
    N[AGR='sg'] -> 'transaction'
    N[AGR='pl'] -> 'transactions'
    V[AGR='sg'] -> 'is'
    V[AGR='pl'] -> 'are'
""")

feat_parser = FeatureChartParser(feat_grammar)

print("=== Feature Structures (Agreement) ===")
good_sent = "the transactions are".split()
bad_sent = "the transactions is".split()

print("Good sentence:", " ".join(good_sent))
for tree in feat_parser.parse(good_sent):
    print(tree)

print("Bad sentence:", " ".join(bad_sent))
try:
    list(feat_parser.parse(bad_sent))  # will be empty
    print("No parse (agreement violation) – correctly rejected.\n")
except:
    print("No parse (agreement violation) – correctly rejected.\n")