#!/usr/bin/env python3

class DFASimulator:
    def __init__(self, states, alphabet, transitions, initial_state, final_states):
        """
        Initializes the DFA with:
        - states (list/set of strings)
        - alphabet (list/set of characters)
        - transitions (dict of dicts, e.g., {'q0': {'a': 'q1', 'b': 'q0'}})
        - initial_state (string)
        - final_states (list/set of strings)
        """
        self.states = set(states)
        self.alphabet = set(alphabet)
        self.transitions = transitions
        self.initial_state = initial_state
        self.final_states = set(final_states)

    def simulate(self, input_string):
        """
        Simulates the DFA on the given input string.
        Returns:
            path (list of states)
            accepted (bool)
            error (string or None)
        """
        path = [self.initial_state]
        current_state = self.initial_state

        for char in input_string:
            if char not in self.alphabet:
                return path, False, f"Invalid symbol '{char}' not in alphabet {self.alphabet}"
            
            if current_state not in self.transitions or char not in self.transitions[current_state]:
                return path, False, f"No transition defined for state '{current_state}' with symbol '{char}'"
            
            next_state = self.transitions[current_state][char]
            path.append(next_state)
            current_state = next_state

        accepted = current_state in self.final_states
        return path, accepted, None

def print_simulation_result(input_string, path, accepted, error):
    print(f"\nInput: {input_string}")
    if error:
        print(f"Error: {error}")
        print("Rejected")
    else:
        print("Transition Path:")
        print(" → ".join(path))
        print("Accepted" if accepted else "Rejected")

def main():
    print("=" * 60)
    print("     DETERMINISTIC FINITE AUTOMATA (DFA) SIMULATOR")
    print("=" * 60)

    # Default DFA description for language: "Strings ending with 'ab'"
    # States: q0, q1, q2
    # Alphabet: a, b
    # Initial state: q0
    # Final states: q2
    default_states = ["q0", "q1", "q2"]
    default_alphabet = ["a", "b"]
    default_initial = "q0"
    default_finals = ["q2"]
    default_transitions = {
        "q0": {"a": "q1", "b": "q0"},
        "q1": {"a": "q1", "b": "q2"},
        "q2": {"a": "q1", "b": "q0"}
    }

    choice = input("Do you want to (1) Use default DFA (ending in 'ab') or (2) Define custom DFA? [Default: 1]: ").strip()

    if choice == '2':
        print("\n--- Define Custom DFA ---")
        states = input("Enter states separated by space (e.g. q0 q1 q2): ").strip().split()
        alphabet = input("Enter alphabet symbols separated by space (e.g. a b): ").strip().split()
        initial_state = input("Enter initial state (e.g. q0): ").strip()
        final_states = input("Enter final/accepting states separated by space (e.g. q2): ").strip().split()
        
        transitions = {}
        print("Enter transitions format: state symbol next_state (Enter 'done' when finished)")
        while True:
            t_input = input("Transition: ").strip()
            if t_input.lower() == 'done':
                break
            parts = t_input.split()
            if len(parts) == 3:
                state, symbol, next_state = parts
                if state not in transitions:
                    transitions[state] = {}
                transitions[state][symbol] = next_state
            else:
                print("Invalid format. Use: state symbol next_state")
        
        dfa = DFASimulator(states, alphabet, transitions, initial_state, final_states)
    else:
        dfa = DFASimulator(default_states, default_alphabet, default_transitions, default_initial, default_finals)
        print("\nUsing Default DFA: Language of strings ending with 'ab'")
        print("States: q0, q1, q2")
        print("Alphabet: a, b")
        print("Initial state: q0")
        print("Final state: q2")

    # Inputs execution loop
    print("\n--- DFA Simulation Execution ---")
    inputs_input = input("Enter input strings separated by space (e.g., abaab abab baab): ").strip()
    
    if not inputs_input:
        # Default run with example
        input_strings = ["abaab", "abab", "baab"]
    else:
        input_strings = inputs_input.split()

    for string in input_strings:
        path, accepted, error = dfa.simulate(string)
        print_simulation_result(string, path, accepted, error)
        print("-" * 60)

if __name__ == "__main__":
    main()
