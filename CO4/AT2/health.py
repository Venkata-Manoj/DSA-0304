import nltk
from nltk.grammar import FeatureGrammar
from nltk.parse import FeatureChartParser
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag
import re

# --------------------------------------------------------------
# Design a Feature Grammar with subcategorization frames
# --------------------------------------------------------------
# We define features:
#   AGR: number/person agreement
#   SUBCAT: subcategorization frame of the verb
#   ROLE: semantic role (agent, patient, etc.)
# The grammar is a simplified but illustrative version.
feat_grammar = FeatureGrammar.fromstring("""
    # Sentence: subject-verb agreement
    S -> NP[AGR=?a] VP[AGR=?a, SUBCAT=?sc]

    # Noun phrases
    NP[AGR=?a, ROLE=agent] -> Det[AGR=?a] N[AGR=?a, SEM='person']
    NP[AGR=?a, ROLE=patient] -> Det[AGR=?a] N[AGR=?a, SEM='thing']
    NP[AGR=?a, ROLE=patient] -> N[AGR=?a, SEM='thing']
    NP[AGR=?a, ROLE=location] -> N[AGR=?a, SEM='place']
    NP[AGR=?a] -> NP[AGR=?a] PP

    # Verb phrase with subcategorization: 
    #   recommends -> needs a VP complement (starting medication and scheduling...)
    VP[AGR=?a, SUBCAT='V+VP'] -> V[AGR=?a, SUBCAT='V+VP'] VP[SUBCAT='inf']
    VP[SUBCAT='inf'] -> VP_inf CC VP_inf
    VP[SUBCAT='inf'] -> VP_inf
    VP_inf -> V_inf[SUBCAT='inf'] NP
    # We'll handle coordinated VPs by a simple rule.

    # Lexical rules with subcat features
    V[AGR='sg', SUBCAT='V+VP'] -> 'recommends'
    V_inf[SUBCAT='inf'] -> 'starting'
    V_inf[SUBCAT='inf'] -> 'scheduling'
    N[AGR='sg', SEM='person'] -> 'doctor' | 'patient'
    N[AGR='sg', SEM='thing'] -> 'medication' | 'follow-up' | 'week' | 'visit'
    N[AGR='sg', SEM='place'] -> 'chennai'
    Det[AGR='sg'] -> 'the' | 'a'
    CC -> 'and'
    # Additional: relative clause "who reviewed ..." we simplify by not handling it fully.
    # We'll just add a rule to include it as a modifier.
    NP[AGR=?a] -> NP[AGR=?a] RelClause
    RelClause -> 'who' VP
    VP -> V_review NP PP
    V_review -> 'reviewed'
    # Time/place expression
    PP -> P NP
    P -> 'last' | 'in'
    # The PP "last week" attaches to the VP of review.
    # 'follow-up visit': let's adjust NP to support noun compounds or treat 'follow-up' as adjective
    NP[AGR=?a, ROLE=patient] -> Det[AGR=?a] N[AGR=?a, SEM='thing'] N[AGR=?a, SEM='thing']
""")

# Our sentence: "The doctor who reviewed the patient last week recommends starting medication and scheduling a follow-up visit in Chennai."
# We'll tokenize and adjust. We need to treat 'follow-up' as one token or split? We'll keep as 'follow-up'.
sentence = "The doctor who reviewed the patient last week recommends starting medication and scheduling a follow-up visit in Chennai."
# Tokenize - we'll keep it simple: split by spaces and remove punctuation.
tokens = [word.lower() for word in word_tokenize(sentence) if word not in ['.', ',']]
# But we have 'follow-up' and 'Chennai' - okay.

# Parse with FeatureChartParser
parser = FeatureChartParser(feat_grammar)

print("=== Feature Grammar Parsing (Medical Sentence) ===")
parses = list(parser.parse(tokens))
if parses:
    print(f"Number of parses: {len(parses)}")
    best_tree = parses[0]  # first parse
    print(best_tree)
    # ------------------------------------------------------------------
    # b) Extract structured output (Diagnosis, Action, Location)
    # ------------------------------------------------------------------
    print("\n--- Extracting Structured Information ---")
    # We'll traverse the tree and extract based on semantic roles.
    # This is a simplified manual extraction.
    def extract_info(tree):
        # Recursively find NPs with roles.
        diagnosis = None
        actions = []
        location = None
        for subtree in tree.subtrees():
            label = subtree.label()
            # If it is a FeatStructNonterminal, it behaves like a dict with custom Feature keys
            if hasattr(label, 'keys'):
                # Extract features into a standard dict
                features = {str(k): label[k] for k in label.keys()}
                label_name = features.get('*type*', '')
                
                if label_name == 'NP' and features.get('ROLE') == 'agent':
                    pass
                if label_name in ['VP_inf', 'VP_inf[]']:
                    action_words = []
                    # Filter out helper words
                    for leaf in subtree.leaves():
                        if leaf not in ['and', 'a', 'the', 'in', 'chennai']:
                            action_words.append(leaf)
                    action_phrase = " ".join(action_words)
                    if action_phrase not in actions:
                        actions.append(action_phrase)
                if label_name == 'NP' and features.get('ROLE') == 'location':
                    location = " ".join(subtree.leaves()).capitalize()
        # Diagnosis is not explicit; we can infer that it might be absent.
        diagnosis = "Not explicitly stated"
        return diagnosis, actions, location

    diag, acts, loc = extract_info(best_tree)
    print(f"Diagnosis: {diag}")
    print(f"Actions (Treatments): {acts}")
    print(f"Location: {loc}")
else:
    print("No parse found – grammar may need more rules to fully cover the sentence.")
    print("The grammar is simplified for demonstration; in practice it would be much richer.")