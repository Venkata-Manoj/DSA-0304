def classify_dialogue_acts(utterances):
    """
    Classifies each utterance into a dialogue act.
    """
    da_sequence = []
    for utterance in utterances:
        text = utterance.lower().strip()
        da = 'Other'

        # Rule-based classification
        if text.startswith('can you') or text.startswith('could you') or text.startswith('i want'):
            da = 'Request'
        elif '?' in text and ('where' in text or 'when' in text or 'what' in text):
            da = 'Question'
        elif text.startswith('i want') or text.startswith('i need') or ('going to' in text):
            da = 'Inform'
        elif 'booked' in text or 'confirmed' in text or 'done' in text:
            da = 'Action'
        elif 'sure' in text or 'okay' in text:
            da = 'Confirmation'

        da_sequence.append((utterance, da))
    return da_sequence


# Example usage
conversation = [
    "Can you book a train ticket for me?",
    "Sure, where would you like to travel?",
    "I want to go to Chennai.",
    "Your ticket has been booked."
]
acts = classify_dialogue_acts(conversation)
for utt, da in acts:
    print(f"{utt} -> {da}")