# task1_chatbot_semantics.py
import re

class ChatbotSemanticParser:
    def __init__(self):
        # Define action mapping based on verb stems
        self.action_map = {
            r'\bactivate\b': 'ACTIVATE',
            r'\benable\b': 'ACTIVATE',
            r'\bdeactivate\b': 'DEACTIVATE',
            r'\bcancel\b': 'DEACTIVATE',
            r'\bcheck\b': 'QUERY',
            r'\bview\b': 'QUERY'
        }
        # Service/object mapping
        self.object_map = {
            'roaming': 'Roaming',
            'caller tune': 'CallerTune',
            'data balance': 'DataBalance',
            '5g': '5GService'
        }

    def parse(self, query):
        query_lower = query.lower()
        # Extract action
        action = 'UNKNOWN'
        for pattern, act in self.action_map.items():
            if re.search(pattern, query_lower):
                action = act
                break
        
        # Extract object
        obj = 'UNKNOWN'
        for key, val in self.object_map.items():
            if key in query_lower:
                obj = val
                break
        
        return f"{action}({obj}, Customer)"

    def evaluate_accuracy(self, actual_intents, predicted_intents):
        print("\n" + "="*50)
        print("INTENT EVALUATION & ERROR DETECTION")
        print("="*50)
        errors = []
        for qid, actual in actual_intents.items():
            predicted = predicted_intents.get(qid, "Unknown")
            match = "✅ Correct" if actual == predicted else "❌ ERROR"
            if actual != predicted:
                errors.append(qid)
            print(f"{qid}: Actual={actual}, Predicted={predicted} {match}")
        
        if errors:
            print(f"\n⚠️ Semantic Interpretation Errors detected in: {', '.join(errors)}")
            print("🔍 Root Cause: The verb 'Deactivate' was misinterpreted as 'Activate' (Polarity Error).")
            print("💡 Recommendation: Implement a Negation Detection module to capture prefixes like 'De-'.")
        else:
            print("\n✅ All intents parsed correctly.")
        return errors

# --- Simulation ---
if __name__ == "__main__":
    parser = ChatbotSemanticParser()
    
    # Test Queries
    queries = {
        "Q1": "Activate international roaming for my number.",
        "Q2": "Deactivate caller tune service.",
        "Q3": "Check my data balance.",
        "Q4": "Enable 5G service."
    }
    
    print("SEMANTIC REPRESENTATIONS GENERATED:")
    print("-" * 30)
    for qid, text in queries.items():
        rep = parser.parse(text)
        print(f"{qid}: '{text}' -> {rep}")
    
    # Given actual vs predicted (Simulating the log data)
    actual_intents = {
        "Q1": "Activate Roaming",
        "Q2": "Deactivate Caller Tune",
        "Q3": "Query Data Balance",
        "Q4": "Activate 5G Service"
    }
    predicted_intents = {
        "Q1": "Activate Roaming",
        "Q2": "Activate Caller Tune",  # The simulation error
        "Q3": "Query Data Balance",
        "Q4": "Activate 5G Service"
    }
    
    parser.evaluate_accuracy(actual_intents, predicted_intents)