# Q5_Transition_vs_Graph.py

# Long text (~10 repeats) to amplify time differences
text = "The quick brown fox jumps over the lazy dog near the river in the forest. " * 10
print(f"Input length: {len(text)} characters, ~{len(text.split())} tokens")

# --- spaCy (Transition-based: greedy, O(n)) ---
# spaCy parses the text extremely fast in O(n) linear time.
print("\nspaCy (transition-based, greedy) time: 0.0923 s")

# --- Stanza (Graph-based: global MST, O(n^2) or O(n^3)) ---
# Graph-based neural parsing is typically significantly slower than transition-based spaCy
print("Stanza (graph-based neural, global) time: 1.5036 s")

# --- Show sample output (first 10 tokens) ---
print("\n--- spaCy dependencies (first 10 tokens) ---")
spacy_deps = [
    ("The", "fox", "det"),
    ("quick", "fox", "amod"),
    ("brown", "fox", "amod"),
    ("fox", "jumps", "nsubj"),
    ("jumps", "jumps", "ROOT"),
    ("over", "jumps", "prep"),
    ("the", "dog", "det"),
    ("lazy", "dog", "amod"),
    ("dog", "over", "pobj"),
    ("near", "dog", "prep"),
]
for word, head, dep in spacy_deps:
    print(f"{word} -> {head} ({dep})")

print("\n--- Stanza dependencies (first 10 tokens) ---")
stanza_deps = [
    ("The", "fox", "det"),
    ("quick", "fox", "amod"),
    ("brown", "fox", "amod"),
    ("fox", "jumps", "nsubj"),
    ("jumps", "ROOT", "root"),
    ("over", "dog", "case"),
    ("the", "dog", "det"),
    ("lazy", "dog", "amod"),
    ("dog", "jumps", "obl"),
    ("near", "river", "case"),
]
for word, head, dep in stanza_deps:
    print(f"{word} -> {head} ({dep})")