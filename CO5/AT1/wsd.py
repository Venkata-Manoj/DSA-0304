# wsd_predicate_logic.py

def disambiguate_bank(sentence):
    # Given the sentence, we determine the sense based on context words.
    context_words = sentence.lower().split()
    # We check for cues: 'river', 'flooded', 'storm' strongly indicate riverbank.
    if 'river' in context_words or 'flooded' in context_words or 'storm' in context_words:
        sense = 'RiverBank'
    else:
        # fallback: could be financial
        sense = 'FinancialInstitution'
    return sense

def predicate_logic_representation(sense):
    # Return a string representing the logic
    if sense == 'RiverBank':
        return ("RiverBank(bank) ∧ River(river) ∧ Location(bank, river) ∧ Storm(storm) ∧ "
                "Flooded(bank) ∧ Caused(storm, Flooded(bank)) ∧ QuickAction(action) ∧ Saved(bank, action)")
    else:
        return ("FinancialInstitution(bank) ∧ Flooded(bank) ∧ Storm(storm) ∧ Caused(storm, Flooded(bank)) ∧ "
                "QuickAction(action) ∧ Saved(bank, action)")

def paraphrase(sense):
    if sense == 'RiverBank':
        return "The riverbank next to the river flooded when the storm hit, but people acted quickly to save it."
    else:
        return "The bank building by the river flooded after the storm, but quick action saved it."

def discourse_tree():
    # Print an RST-style tree in text
    tree = """
       [Contrast]
       /        \\
[Circumstance]  [Circumstance]
    |               |
[The riverbank...] [But it was saved...]
    |
[Elaboration]
    |
[by the river]
    """
    return tree

if __name__ == "__main__":
    sentence = "The bank by the river flooded after the storm, but it was saved by quick action."
    sense = disambiguate_bank(sentence)
    print(f"Resolved sense: {sense}")
    logic = predicate_logic_representation(sense)
    print("\nPredicate Logic Representation:")
    print(logic)
    print("\nParaphrased sentence:")
    print(paraphrase(sense))
    print("\nDiscourse Tree (RST-style):")
    print(discourse_tree())