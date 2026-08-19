# Q4_FeatureStructs_vs_Subcat.py
import nltk
from nltk import FeatStruct

# --- 1. Subcategorisation frames (only valency) ---
subcat = {
    'sleeps': ['NP_subj'],
    'eats':   ['NP_subj', 'NP_obj'],
    'gives':  ['NP_subj', 'NP_obj', 'NP_obj2']
}

def check_subcat(verb, args):
    required = subcat.get(verb, [])
    if len(args) == len(required):
        print(f"OK: Subcategorisation OK for '{verb}': {len(args)} arguments.")
    else:
        print(f"Error: Subcategorisation error for '{verb}': expected {len(required)}, got {len(args)}")

print("=== Subcategorisation (argument count only) ===")
check_subcat('eats', ['She', 'apple'])      # correct
check_subcat('sleeps', ['She', 'bed'])      # wrong number (subject only)

# --- 2. Feature structures with unification ---
print("\n=== Feature Structures (agreement + subcat in one) ===")
# Subject feature structure
subj_fs = FeatStruct(NUM='sg', PERS=3, GEND='fem')
print("Subject FS:", subj_fs)

# Verb's subject agreement requirement
verb_fs = FeatStruct(SUBJAGR=FeatStruct(NUM='sg', PERS=3))
print("Verb FS (agreement):", verb_fs)

# Unification succeeds
unified = subj_fs.unify(verb_fs['SUBJAGR'])
print("Unification (success):", unified)

# Verb with plural agreement – unification fails
verb_fs_pl = FeatStruct(SUBJAGR=FeatStruct(NUM='pl', PERS=3))
result_pl = subj_fs.unify(verb_fs_pl['SUBJAGR'])
if result_pl is None:
    print("Unification (failure - number mismatch): None")
else:
    print("Unification (success):", result_pl)

# Feature structure also holds subcategorisation information
verb_full = FeatStruct(SUBJAGR=FeatStruct(NUM='sg', PERS=3), SUBCAT=['NP', 'NP'])
print("\nFull verb FS (agreement + subcat):", verb_full)

# Unify with subject and also check subcat via additional frames (conceptually)
print("-> Feature structures can combine agreement, case, and subcat in one constraint system.")