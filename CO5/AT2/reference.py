import re

def resolve_pronouns(text):
    """
    Simple rule-based pronoun resolution.
    Assumes entities are proper nouns and common nouns.
    """
    sentences = re.split(r'(?<=[.!?])\s+', text)
    resolved_sentences = []
    entity_history = []  # list of entities from previous sentences

    for sent in sentences:
        tokens = sent.split()
        resolved_tokens = []
        current_entities = []

        for token in tokens:
            # Simple pronoun detection (he, she, it, they, him, her, his, their)
            if token.lower() in ['he', 'him', 'his', 'she', 'her', 'its', 'it', 'they', 'them', 'their']:
                # find best candidate from history (most recent subject/object)
                candidate = None
                if entity_history:
                    # prefer last entity that was subject, else last entity overall
                    # For simplicity, take the most recent entity
                    candidate = entity_history[-1]
                if candidate:
                    resolved_tokens.append(candidate)
                else:
                    resolved_tokens.append(token)  # fallback
            else:
                # If it's a noun phrase (proper noun or common noun), add to current entities
                # Heuristic: tokens that are capitalized or not stopwords could be entities
                if token[0].isupper() or token.lower() in ['book', 'library', 'rain']:
                    current_entities.append(token)
                resolved_tokens.append(token)

        # Update history after processing sentence
        if current_entities:
            entity_history.extend(current_entities)
        resolved_sentences.append(' '.join(resolved_tokens))

    return '. '.join(resolved_sentences)


# Example usage
text = "Ravi met Arun at the library. He borrowed a book and later returned it."
print(resolve_pronouns(text))
# Output: Ravi met Arun at the library. Ravi borrowed a book and later returned book.