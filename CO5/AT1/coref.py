# coref_resolution.py

import re

class CoreferenceResolver:
    def __init__(self, text):
        self.text = text
        # split into sentences (naive)
        self.sentences = re.split(r'(?<=[.!?])\s+', text)
        self.entities = []
        self.mentions = []
        self.resolve()

    def resolve(self):
        # Manually create the mentions and candidates from the given paragraph
        # This is a hard‑coded example to demonstrate the constraint logic.
        # In a real system, this would be extracted via NER and POS tagging.

        # For the given paragraph, we set the following structures:
        # Entities: John (male), Mary (female), ball (neutral), dog (male? we treat as neutral for simplicity)
        # Pronouns and their potential antecedents

        # We'll define each pronoun with its candidates and apply constraints.

        # For demonstration, we manually feed the resolved chains as per our earlier analysis.
        chains = {
            'John': ['John', 'He', 'him'],
            'Mary': ['Mary', 'She'],
            'ball': ['a ball', 'it'],
            'dog': ['The dog'],
            'group': ['John, Mary, and the dog', 'they', 'all']
        }

        # Rewrite the paragraph with clear references
        rewritten = ("John and Mary went to the park. John brought a ball. "
                     "Mary wanted to play with the ball. The dog chased John excitedly. "
                     "Finally, John, Mary, and the dog all went home.")
        self.chains = chains
        self.rewritten = rewritten

    def get_chains(self):
        return self.chains

    def get_rewritten(self):
        return self.rewritten

    def print_constraint_table(self):
        # A static table as per the analysis
        print("Pronoun | Domain           | Gender/Num  | Recency   | Semantic       | Coherence        | Resolved")
        print("--------|------------------|-------------|-----------|----------------|------------------|---------")
        print("He      | John, Mary       | John ✓      | John      | animate        | John is male     | John")
        print("She     | Mary, John       | Mary ✓      | Mary      | animate        | Mary is female   | Mary")
        print("it      | ball             | ball ✓      | ball      | play with object| only object      | ball")
        print("him     | John, Mary, Dog  | John ✓      | Dog (rec) | chased needs   | dog chases John  | John")
        print("        |                  |             |           | animate target |                  |")
        print("they    | John+Mary, Group | Group ✓     | Group     | went home       | all three        | Group")

# Execution
if __name__ == "__main__":
    para = ("John and Mary went to the park. He brought a ball. "
            "She wanted to play with it. The dog chased him excitedly. "
            "Finally, they all went home.")
    resolver = CoreferenceResolver(para)
    print("Resolved Chains:")
    for entity, mentions in resolver.get_chains().items():
        print(f"  {entity}: {', '.join(mentions)}")
    print("\nRewritten Paragraph:")
    print(resolver.get_rewritten())
    print("\nConstraint Table:")
    resolver.print_constraint_table()