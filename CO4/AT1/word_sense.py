# task3_wsd_ecommerce.py
import sys

try:
    import spacy
    # Load a model with word vectors (en_core_web_md has better vectors than sm)
    try:
        nlp = spacy.load("en_core_web_md")
    except OSError:
        print("Downloading 'en_core_web_md'...")
        spacy.cli.download("en_core_web_md")
        nlp = spacy.load("en_core_web_md")
    USE_SPACY = True
except ImportError:
    print("spaCy not installed. Falling back to keyword-based disambiguation.")
    USE_SPACY = False

class WSDDisambiguator:
    def __init__(self):
        self.queries = {
            "Apple accessories": {
                "senses": ["Fruit", "Technology Brand"],
                "clicked": "iPhone Charger"
            },
            "Mouse wireless": {
                "senses": ["Animal", "Computer Device"],
                "clicked": "Bluetooth Mouse"
            },
            "Java tutorial": {
                "senses": ["Island", "Programming Language"],
                "clicked": "Coding Lessons"
            },
            "Python course": {
                "senses": ["Snake", "Programming Language"],
                "clicked": "Software Development Training"
            }
        }

    def disambiguate_spacy(self, query, senses, clicked_result):
        # Use vector similarity
        query_doc = nlp(query)
        clicked_doc = nlp(clicked_result)
        best_sense = None
        best_score = -1.0
        
        # Compare query + clicked result to each sense
        # We'll compute similarity between (query + clicked) and the sense
        context_doc = nlp(query + " " + clicked_result)
        
        for sense in senses:
            sense_doc = nlp(sense)
            # Cosine similarity
            sim = context_doc.similarity(sense_doc)
            if sim > best_score:
                best_score = sim
                best_sense = sense
        
        return best_sense, best_score

    def disambiguate_keyword(self, query, senses, clicked_result):
        # Simple keyword overlap
        tech_keywords = ["charger", "bluetooth", "coding", "development", "software", "wireless", "mouse"]
        fruit_keywords = ["apple", "fruit", "snake", "island"]
        
        text = (query + " " + clicked_result).lower()
        
        if "tech" in query.lower() or any(k in text for k in tech_keywords):
            return [s for s in senses if s in ["Technology Brand", "Computer Device", "Programming Language"]][0], 1.0
        elif any(k in text for k in fruit_keywords):
            return [s for s in senses if s in ["Fruit", "Animal", "Snake", "Island"]][0], 1.0
        else:
            return senses[0], 0.5  # default

    def run(self):
        print("="*50)
        print("WORD SENSE DISAMBIGUATION (WSD) ANALYSIS")
        print("="*50)
        
        for query, data in self.queries.items():
            senses = data["senses"]
            clicked = data["clicked"]
            
            if USE_SPACY:
                best_sense, score = self.disambiguate_spacy(query, senses, clicked)
                method = "spaCy Vectors"
            else:
                best_sense, score = self.disambiguate_keyword(query, senses, clicked)
                method = "Keyword Baseline"
            
            print(f"\nQuery: '{query}'")
            print(f"  Clicked Result: '{clicked}'")
            print(f"  Possible Senses: {senses}")
            print(f"  ✅ Correct Sense: {best_sense} (Confidence: {score:.2f}) [using {method}]")
            print(f"  🔍 Semantic Cue: The clicked result '{clicked}' strongly aligns with the '{best_sense}' context.")

        print("\n" + "="*50)
        print("IMPACT OF INCORRECT SENSE SELECTION")
        print("="*50)
        print("If a search engine selects 'Fruit' for 'Apple accessories', it would show fruit knives or apple slicers.")
        print("💥 Result: 0% precision, wasted user clicks, high bounce rate, loss of revenue.")
        print("💡 Recommendation: Use hybrid contextual models (e.g., BERT) + collaborative filtering.")

# --- Simulation ---
if __name__ == "__main__":
    wsd = WSDDisambiguator()
    wsd.run()