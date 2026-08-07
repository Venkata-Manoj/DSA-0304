"""
Exp-10.py: Transformation-Based Tagging (Brill Tagging Paradigm)
Applies transformation rules to refine initial baseline POS tags.
"""

class TransformationBasedTagger:
    def __init__(self):
        # Default tag for unclassified words
        self.default_tag = 'NN'
        
        # Transformation Rules: (condition_function, new_tag, rule_name)
        self.rules = [
            # Rule 1: If word follows 'to' or modal 'can/will/to', change NN -> VB
            (lambda i, words, tags: i > 0 and words[i-1].lower() in ['to', 'can', 'will', 'must'], 'VB', "Change NN to VB after 'to/can/will'"),
            # Rule 2: If word ends in 'ed', change NN/VB -> VBD
            (lambda i, words, tags: words[i].endswith('ed'), 'VBD', "Change to VBD if word ends in 'ed'"),
            # Rule 3: If word ends in 'ly', change NN -> RB
            (lambda i, words, tags: words[i].endswith('ly'), 'RB', "Change to RB if word ends in 'ly'"),
            # Rule 4: If word is 'the', 'a', 'an', change NN -> DT
            (lambda i, words, tags: words[i].lower() in ['the', 'a', 'an'], 'DT', "Change to DT for articles"),
        ]

    def tag(self, words):
        # Phase 1: Initial Default Tagging
        tags = [self.default_tag] * len(words)
        initial_state = list(zip(words, tags))

        print("Phase 1: Initial Default Tagging (Assign 'NN' to all):")
        print(initial_state)

        applied_rules_log = []

        # Phase 2: Apply Transformation Rules iteratively
        for rule_func, new_tag, rule_desc in self.rules:
            for i in range(len(words)):
                if rule_func(i, words, tags):
                    old_tag = tags[i]
                    if old_tag != new_tag:
                        tags[i] = new_tag
                        applied_rules_log.append(f"Applied Rule on '{words[i]}': {old_tag} -> {new_tag} ({rule_desc})")

        return list(zip(words, tags)), applied_rules_log

def demonstrate_transformation_tagging():
    print("=== EXP-10: TRANSFORMATION-BASED TAGGING (BRILL TAGGER) ===\n")

    sentence = "The student wanted to run quickly."
    words = sentence.replace('.', '').split()

    tagger = TransformationBasedTagger()
    final_tags, rule_log = tagger.tag(words)

    print("\nPhase 2: Applied Transformation Rules:")
    for log in rule_log:
        print(f"  - {log}")

    print("\nFinal Transformation-Based POS Tags:")
    for w, t in final_tags:
        print(f"  {w:<12} -> {t}")

if __name__ == "__main__":
    demonstrate_transformation_tagging()
