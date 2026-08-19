def generate_sentence(semantic_rep):
    """
    Converts a semantic representation to a natural language sentence.
    semantic_rep: dict with keys 'Action', 'Agent', 'Object', 'Tense'
    """
    # Lexical selection
    verb_map = {'Buy': 'buy', 'Read': 'read', 'Play': 'play'}
    agent_map = {'Student': 'the student', 'Boy': 'the boy', 'Girl': 'the girl'}
    object_map = {'Book': 'a book', 'Football': 'football', 'Car': 'a car'}

    verb = verb_map.get(semantic_rep['Action'], semantic_rep['Action'].lower())
    agent = agent_map.get(semantic_rep['Agent'], semantic_rep['Agent'])
    obj = object_map.get(semantic_rep['Object'], semantic_rep['Object'])

    # Inflect verb for tense
    if semantic_rep['Tense'] == 'Past':
        if verb == 'buy':
            verb = 'bought'
        elif verb == 'read':
            verb = 'read'  # same spelling
        elif verb == 'play':
            verb = 'played'
        else:
            verb += 'ed'  # naive past

    # Structure: Agent + Verb + Object
    sentence = f"{agent} {verb} {obj}."
    return sentence.capitalize()


# Example usage
sem_input = {
    'Action': 'Buy',
    'Agent': 'Student',
    'Object': 'Book',
    'Tense': 'Past'
}
print(generate_sentence(sem_input))
# Output: The student bought a book.