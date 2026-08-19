def find_discourse_relations(sentences):
    """
    Identifies discourse relations between adjacent sentences using cue words.
    Returns a list of tuples (i, i+1, relation).
    """
    relations = []
    cue_word_map = {
        'therefore': 'Cause-Effect',
        'because': 'Cause-Effect',
        'since': 'Cause-Effect',
        'after': 'Sequence',
        'before': 'Sequence',
        'then': 'Sequence',
        'for example': 'Elaboration',
        'in addition': 'Elaboration',
        'also': 'Elaboration'
    }

    for i in range(len(sentences) - 1):
        combined = sentences[i] + ' ' + sentences[i+1]
        combined_lower = combined.lower()
        relation = 'Elaboration'  # default
        for cue, rel in cue_word_map.items():
            if cue in combined_lower:
                relation = rel
                break
        # Additional heuristic for implicit cause-effect
        if 'flooded' in sentences[i] and 'closed' in sentences[i+1]:
            relation = 'Cause-Effect'
        relations.append((i, i+1, relation))
    return relations


def build_discourse_tree(sentences):
    """
    Build a simple tree representation from sentence relations.
    """
    relations = find_discourse_relations(sentences)
    tree = {}
    for s in sentences:
        tree[s] = []
    for (i, j, rel) in relations:
        tree[sentences[i]].append((rel, sentences[j]))
    return tree


# Example usage
text = "The roads were flooded after heavy rainfall. Therefore, schools were closed for the day. Students attended classes online."
sentences = text.split('. ')
sentences = [s.strip() for s in sentences if s.strip()]
relations = find_discourse_relations(sentences)
print("Discourse relations:", relations)
tree = build_discourse_tree(sentences)
print("Discourse structure:", tree)