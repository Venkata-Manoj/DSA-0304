"""
Exp-11.py: Top-Down Parser for Context-Free Grammars (CFG)
Implements a top-down recursive parser matching grammar production rules.
"""

class TopDownCFGParser:
    def __init__(self, grammar):
        self.grammar = grammar

    def parse(self, start_symbol, tokens):
        def parse_symbol(symbol, token_index):
            if token_index >= len(tokens) and symbol in self.grammar:
                return False, token_index, None

            # Terminal symbol check
            if symbol not in self.grammar:
                if token_index < len(tokens) and tokens[token_index] == symbol:
                    return True, token_index + 1, (symbol,)
                return False, token_index, None

            # Non-terminal expansion
            for production in self.grammar[symbol]:
                current_idx = token_index
                children = []
                match = True
                
                for sub_symbol in production:
                    success, next_idx, child_tree = parse_symbol(sub_symbol, current_idx)
                    if not success:
                        match = False
                        break
                    children.append(child_tree)
                    current_idx = next_idx

                if match:
                    return True, current_idx, (symbol, children)

            return False, token_index, None

        success, final_idx, tree = parse_symbol(start_symbol, 0)
        if success and final_idx == len(tokens):
            return True, tree
        return False, None

def demonstrate_top_down_parser():
    print("=== EXP-11: TOP-DOWN RECURSIVE DESCENT CFG PARSER ===\n")

    # Context-Free Grammar Rules
    grammar = {
        'S': [['NP', 'VP']],
        'NP': [['DT', 'NN']],
        'VP': [['V', 'NP'], ['V']],
        'DT': [['the'], ['a']],
        'NN': [['cat'], ['dog'], ['mouse']],
        'V': [['chased'], ['saw'], ['ate']]
    }

    parser = TopDownCFGParser(grammar)

    test_sentences = [
        "the cat chased a mouse",
        "a dog saw the cat",
        "the mouse ate"
    ]

    for sent in test_sentences:
        tokens = sent.split()
        is_valid, parse_tree = parser.parse('S', tokens)
        print(f"Sentence: '{sent}'")
        print(f"Parsing Result: {'VALID' if is_valid else 'INVALID'}")
        if is_valid:
            print(f"Parse Tree  : {parse_tree}\n")

if __name__ == "__main__":
    demonstrate_top_down_parser()
