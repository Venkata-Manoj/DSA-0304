def translate_hybrid(source_sentence, target_lang='fr'):
    """
    Simplified hybrid MT: parse source, generate Interlingua,
    produce candidates, score with a language model (simulated).
    """
    # Step 1: Source analysis (simplified)
    # Parse into predicate, agent, theme, tense
    # For this example, we handle only "The boy is playing football."
    if source_sentence.lower() == "the boy is playing football.":
        interlingua = {
            'predicate': 'play',
            'agent': 'boy',
            'theme': 'football',
            'tense': 'present continuous'
        }
    else:
        # fallback: treat as unknown
        interlingua = {'predicate': 'unknown'}

    # Step 2: Candidate generation (rule-based for French)
    candidates = []
    if interlingua['predicate'] == 'play':
        candidates = [
            "Le garçon joue au football.",
            "Le garçon est en train de jouer au football.",
            "Le garçon joue football."   # ungrammatical
        ]
    else:
        candidates = ["Translation not available."]

    # Step 3: Statistical scoring (simulated using a simple heuristic)
    # In practice, you would use a language model or phrase table.
    # Here we assign scores based on known grammaticality.
    candidate_scores = {
        "Le garçon joue au football.": 0.98,
        "Le garçon est en train de jouer au football.": 0.95,
        "Le garçon joue football.": 0.20
    }

    best_candidate = max(candidates, key=lambda c: candidate_scores.get(c, 0.0))

    # Step 4: Final translation
    return best_candidate


# Example usage
source = "The boy is playing football."
print(translate_hybrid(source))
# Output: Le garçon joue au football.