# task4_healthcare_semantics.py
import sys
try:
    import spacy
    try:
        nlp = spacy.load("en_core_web_sm")
    except OSError:
        print("Downloading 'en_core_web_sm'...")
        spacy.cli.download("en_core_web_sm")
        nlp = spacy.load("en_core_web_sm")
    USE_SPACY = True
except ImportError:
    print("spaCy is required for this task. Please install: pip install spacy && python -m spacy download en_core_web_sm")
    sys.exit(1)

class HealthcareSemanticAnalyzer:
    def __init__(self):
        self.sentences = [
            "Doctor prescribed medicine to patient.",
            "Patient reported severe headache.",
            "Nurse monitored patient continuously.",
            "Medicine reduced blood pressure."
        ]
        # We'll store the roles
        self.results = []

    def parse_and_assign_roles(self, sentence):
        doc = nlp(sentence)
        roles = {
            "Agent": None,
            "Patient/Theme": None,
            "Recipient": None,
            "Instrument": None,
            "Symptom": None
        }
        
        # Extract core dependencies
        nsubj = None  # subject
        dobj = None   # direct object
        pobj = None   # object of preposition
        
        for token in doc:
            if token.dep_ == "nsubj":
                nsubj = token.text
            if token.dep_ == "dobj":
                dobj = token.text
            if token.dep_ == "pobj" and token.head.text in ["to", "for", "of"]:
                pobj = token.text
        
        # Heuristic role mapping based on verb
        verb = None
        for token in doc:
            if token.pos_ == "VERB":
                verb = token.lemma_
                break
        
        # Assign roles based on syntax
        if nsubj:
            # Usually Agent, but if verb is "reported" with Patient as subject, it's an Experiencer/Agent
            if verb in ["report", "monitor", "prescribe", "reduce"]:
                roles["Agent"] = nsubj
            else:
                roles["Agent"] = nsubj  # fallback
        
        if dobj:
            # Usually Patient/Theme
            if verb == "prescribe":
                roles["Patient/Theme"] = dobj  # the medicine is the theme
            elif verb == "report":
                roles["Symptom"] = dobj  # reported headache
            elif verb == "monitor":
                roles["Patient/Theme"] = dobj
            elif verb == "reduce":
                roles["Patient/Theme"] = dobj  # reduced blood pressure
            else:
                roles["Patient/Theme"] = dobj
        
        if pobj:
            # Usually Recipient (if prep "to") or Instrument
            if verb == "prescribe":
                roles["Recipient"] = pobj  # patient
            else:
                roles["Recipient"] = pobj
        
        # Additional domain logic: if "medicine" is the subject, it acts as Instrument/Cause
        if nsubj and "medicine" in nsubj.lower():
            roles["Instrument"] = nsubj
            # The dobj is the Patient
            if dobj:
                roles["Patient/Theme"] = dobj
        
        # Clean up None values
        roles = {k: v for k, v in roles.items() if v is not None}
        
        return {
            "sentence": sentence,
            "parse": f"{nsubj} (Subj) -> {verb} -> {dobj} (Obj) [+ {pobj if pobj else ''}]",
            "roles": roles
        }

    def analyze_all(self):
        print("="*60)
        print("SYNTAX-DRIVEN SEMANTIC ROLE ASSIGNMENT")
        print("="*60)
        
        for sent in self.sentences:
            result = self.parse_and_assign_roles(sent)
            self.results.append(result)
            
            print(f"\n📝 Sentence: \"{result['sentence']}\"")
            print(f"   Parse Structure: {result['parse']}")
            print("   Assigned Semantic Roles:")
            for role, entity in result['roles'].items():
                print(f"      - {role}: '{entity}'")

        print("\n" + "="*60)
        print("EVALUATION & POTENTIAL ERRORS")
        print("="*60)
        print("✅ Appropriateness: The assignments are mostly correct.")
        print("   - 'Doctor' mapped to Agent, 'patient' to Recipient, 'headache' to Symptom.")
        print("⚠️  Error Scenario: In passive voice ('Medicine was prescribed by Doctor'),")
        print("   the parser might incorrectly assign 'Medicine' as Agent if it only looks at Subject.")
        print("💡 Recommendation: Combine dependency parsing with a domain ontology (UMLS) and")
        print("   Frame Semantics (PropBank) to handle passive voice and complex noun chunks.")

# --- Simulation ---
if __name__ == "__main__":
    analyzer = HealthcareSemanticAnalyzer()
    analyzer.analyze_all()