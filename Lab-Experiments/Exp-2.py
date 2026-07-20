"""
Exp-2.py: Basic Finite State Automaton (FSA)
Implements a DFA to recognize strings over {a, b} ending with 'ab'.
"""

class FSAEndsWithAB:
    def __init__(self):
        # States: 0 (Start/Initial), 1 (Saw 'a'), 2 (Saw 'ab' - Accepting)
        self.start_state = 0
        self.accept_states = {2}
        
        # Transition Table: (current_state, input_char) -> next_state
        self.transitions = {
            (0, 'a'): 1,
            (0, 'b'): 0,
            (1, 'a'): 1,
            (1, 'b'): 2,
            (2, 'a'): 1,
            (2, 'b'): 0,
        }

    def process(self, input_string):
        current_state = self.start_state
        trace = [current_state]

        for char in input_string:
            if char not in ('a', 'b'):
                return False, f"Invalid character '{char}' in alphabet {{a, b}}"
            current_state = self.transitions.get((current_state, char), 0)
            trace.append(current_state)

        is_accepted = current_state in self.accept_states
        return is_accepted, trace

def demonstrate_fsa():
    fsa = FSAEndsWithAB()
    test_strings = ["ab", "aab", "abaab", "aba", "bbbb", "baba", "ababa", "ab"]

    print("=== EXP-2: FINITE STATE AUTOMATON (Strings ending with 'ab') ===\n")
    print("DFA Definition:")
    print("  States: {q0, q1, q2}")
    print("  Alphabet: {a, b}")
    print("  Start State: q0")
    print("  Accepting State: q2 (ends with 'ab')\n")

    for s in test_strings:
        accepted, trace = fsa.process(s)
        status = "ACCEPTED" if accepted else "REJECTED"
        state_path = " -> ".join(f"q{st}" for st in trace)
        print(f"Input: '{s:8s}' | Status: {status:8s} | State Trace: {state_path}")

if __name__ == "__main__":
    demonstrate_fsa()
