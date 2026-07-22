"""
Exp-4.py: Finite-State Machine for Morphological Parsing (Plural Generator)
Implements an FSM for generating plural forms of English nouns.
"""

class PluralMorphologicalFSM:
    def __init__(self):
        # Irregular plurals lookup
        self.irregulars = {
            "child": "children",
            "man": "men",
            "woman": "women",
            "tooth": "teeth",
            "foot": "feet",
            "mouse": "mice",
            "goose": "geese",
            "ox": "oxen",
            "person": "people"
        }

    def pluralize(self, word):
        w = word.lower().strip()
        
        # Check irregulars
        if w in self.irregulars:
            return self.irregulars[w], "Rule: Irregular Noun Lookup"

        # FSM State-based Morphological Parsing
        if w.endswith(('s', 'x', 'z', 'ch', 'sh')):
            # State: Sibilant ending -> append 'es'
            return w + "es", "Rule: Sibilant ending (-s, -x, -z, -ch, -sh) + 'es'"
        elif len(w) > 1 and w.endswith('y') and w[-2] not in 'aeiou':
            # State: Consonant + y -> replace 'y' with 'ies'
            return w[:-1] + "ies", "Rule: Consonant + 'y' -> '-ies'"
        elif w.endswith(('fe', 'f')) and not w.endswith(('roof', 'chief', 'cliff', 'belief')):
            # State: -f or -fe ending -> replace with 'ves'
            if w.endswith('fe'):
                return w[:-2] + "ves", "Rule: '-fe' -> '-ves'"
            else:
                return w[:-1] + "ves", "Rule: '-f' -> '-ves'"
        elif w.endswith('o') and w[-2] not in 'aeiou':
            # State: Consonant + o -> append 'es'
            return w + "es", "Rule: Consonant + 'o' + 'es'"
        else:
            # State: Default -> append 's'
            return w + "s", "Rule: Default plural suffix '+s'"

def demonstrate_plural_fsm():
    fsm = PluralMorphologicalFSM()
    test_words = [
        "cat", "bus", "box", "match", "quiz", 
        "baby", "day", "leaf", "knife", "hero", 
        "child", "man", "foot", "mouse", "cliff"
    ]

    print("=== EXP-4: FINITE-STATE MACHINE FOR MORPHOLOGICAL PARSING ===\n")
    print(f"{'Singular':<12} | {'Plural Output':<15} | {'Applied Rule':<40}")
    print("-" * 75)

    for word in test_words:
        plural, rule = fsm.pluralize(word)
        print(f"{word:<12} | {plural:<15} | {rule:<40}")

if __name__ == "__main__":
    demonstrate_plural_fsm()
