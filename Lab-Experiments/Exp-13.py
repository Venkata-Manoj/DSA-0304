"""
Exp-13.py: Parse Tree Generation for Context-Free Grammar
Generates structural parse trees for sentences using NLTK's ChartParser.
"""

from nltk.grammar import CFG
from nltk.parse import ChartParser

def demonstrate_parse_tree():
    print("=== EXP-13: PARSE TREE GENERATION USING CFG ===\n")

    # Define Context-Free Grammar
    cfg_grammar = CFG.fromstring("""
        S -> NP VP
        PP -> P NP
        NP -> Det N | Det N PP
        VP -> V NP | VP PP
        Det -> 'the' | 'a'
        N -> 'dog' | 'cat' | 'park' | 'telescope'
        V -> 'saw' | 'chased'
        P -> 'in' | 'with'
    """)

    sentence = "the dog saw a cat in the park"
    tokens = sentence.split()

    print("Grammar Productions:")
    for prod in cfg_grammar.productions():
        print(f"  {prod}")

    print(f"\nSentence: '{sentence}'")
    parser = ChartParser(cfg_grammar)
    trees = list(parser.parse(tokens))

    print(f"\nNumber of Parse Trees Generated: {len(trees)}")
    for i, tree in enumerate(trees, 1):
        print(f"\nParse Tree #{i}:")
        print(tree)
        print("\nIndented Structure:")
        tree.pprint()

if __name__ == "__main__":
    demonstrate_parse_tree()
