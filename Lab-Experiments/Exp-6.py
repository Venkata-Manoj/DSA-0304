"""
Exp-6.py: Basic Bigram N-gram Model for Text Generation
Builds a Bigram language model and generates text sequences.
"""

import random
from collections import defaultdict, Counter

class BigramModel:
    def __init__(self):
        # Bigram transition frequencies: word -> Counter(next_word)
        self.bigrams = defaultdict(Counter)
        self.vocab = set()

    def train(self, text):
        words = text.lower().split()
        self.vocab.update(words)
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]
            self.bigrams[w1][w2] += 1

    def generate_text(self, start_word, num_words=10):
        current_word = start_word.lower()
        if current_word not in self.bigrams:
            # Fallback to random word if seed word not in corpus
            current_word = random.choice(list(self.vocab))

        result = [current_word]

        for _ in range(num_words - 1):
            next_words_counts = self.bigrams[current_word]
            if not next_words_counts:
                break
            
            # Select next word based on probability distribution
            total = sum(next_words_counts.values())
            words, counts = zip(*next_words_counts.items())
            probabilities = [c / total for c in counts]
            
            next_word = random.choices(words, weights=probabilities, k=1)[0]
            result.append(next_word)
            current_word = next_word

        return " ".join(result)

def demonstrate_bigram():
    corpus = """
    the natural language processing field is growing rapidly.
    natural language processing helps computers understand human language.
    language processing involves text analysis, speech recognition, and machine translation.
    computers learn natural language processing using statistics and deep learning.
    """

    print("=== EXP-6: BIGRAM N-GRAM MODEL FOR TEXT GENERATION ===\n")
    model = BigramModel()
    model.train(corpus)

    print("Sample Bigram Transition Probabilities:")
    for word in ["natural", "language", "processing"]:
        next_counts = model.bigrams[word]
        total = sum(next_counts.values())
        probs = {w: round(c / total, 2) for w, c in next_counts.items()}
        print(f"  P(next_word | '{word}') = {probs}")

    print("\nGenerated Text Sequences:")
    seed_words = ["natural", "language", "processing", "computers"]
    for seed in seed_words:
        generated = model.generate_text(seed, num_words=8)
        print(f"  Seed: '{seed}' -> Generated: \"{generated}\"")

if __name__ == "__main__":
    demonstrate_bigram()
