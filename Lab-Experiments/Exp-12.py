"""
Exp-12.py: Earley Parser for Context-Free Grammars
Implements the Earley algorithm (Predictor, Scanner, Completer) for CFG parsing.
"""

class State:
    def __init__(self, rule_lhs, rule_rhs, dot_pos, start_idx):
        self.lhs = rule_lhs
        self.rhs = rule_rhs
        self.dot = dot_pos
        self.start = start_idx

    @property
    def is_complete(self):
        return self.dot >= len(self.rhs)

    @property
    def next_symbol(self):
        return None if self.is_complete else self.rhs[self.dot]

    def __eq__(self, other):
        return (self.lhs, self.rhs, self.dot, self.start) == (other.lhs, other.rhs, other.dot, other.start)

    def __hash__(self):
        return hash((self.lhs, tuple(self.rhs), self.dot, self.start))

    def __repr__(self):
        rhs_str = " ".join(self.rhs[:self.dot]) + " • " + " ".join(self.rhs[self.dot:])
        return f"[{self.lhs} -> {rhs_str.strip()}, start={self.start}]"

class EarleyParser:
    def __init__(self, grammar):
        self.grammar = grammar

    def parse(self, start_symbol, tokens):
        chart = [[] for _ in range(len(tokens) + 1)]

        # Initial dummy rule: S' -> S
        init_state = State("S'", [start_symbol], 0, 0)
        chart[0].append(init_state)

        for i in range(len(tokens) + 1):
            added_states = set(chart[i])
            j = 0
            while j < len(chart[i]):
                state = chart[i][j]
                if not state.is_complete:
                    next_sym = state.next_symbol
                    if next_sym in self.grammar:
                        # PREDICTOR
                        for prod in self.grammar[next_sym]:
                            new_st = State(next_sym, prod, 0, i)
                            if new_st not in added_states:
                                chart[i].append(new_st)
                                added_states.add(new_st)
                    else:
                        # SCANNER
                        if i < len(tokens) and tokens[i] == next_sym:
                            new_st = State(state.lhs, state.rhs, state.dot + 1, state.start)
                            chart[i + 1].append(new_st)
                else:
                    # COMPLETER
                    for prev_st in chart[state.start]:
                        if not prev_st.is_complete and prev_st.next_symbol == state.lhs:
                            new_st = State(prev_st.lhs, prev_st.rhs, prev_st.dot + 1, prev_st.start)
                            if new_st not in added_states:
                                chart[i].append(new_st)
                                added_states.add(new_st)
                j += 1

        # Check acceptance
        final_state = State("S'", [start_symbol], 1, 0)
        accepted = final_state in chart[len(tokens)]
        return accepted, chart

def demonstrate_earley():
    print("=== EXP-12: EARLEY PARSER FOR CONTEXT-FREE GRAMMARS ===\n")

    grammar = {
        'S': [['NP', 'VP']],
        'NP': [['Det', 'N']],
        'VP': [['V', 'NP'], ['V']],
        'Det': [['the'], ['a']],
        'N': [['bird'], ['sky']],
        'V': [['flies'], ['sees']]
    }

    parser = EarleyParser(grammar)
    sentence = "the bird flies"
    tokens = sentence.split()

    accepted, chart = parser.parse('S', tokens)

    print(f"Sentence: '{sentence}'")
    print(f"Earley Parsing Result: {'ACCEPTED' if accepted else 'REJECTED'}\n")

    print("State Charts per Token Index:")
    for idx, state_list in enumerate(chart):
        token_str = tokens[idx-1] if idx > 0 else "START"
        print(f"\n--- Chart[{idx}] (Input token: '{token_str}') ---")
        for state in state_list:
            print(f"  {state}")

if __name__ == "__main__":
    demonstrate_earley()
