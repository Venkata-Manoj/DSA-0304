import re
from collections import defaultdict, Counter
import math

class NGramModel:
    def __init__(self, corpus, n=3):
        """
        Initialize and build an N-Gram Language Model.
        :param corpus: String containing input text data.
        :param n: Order of the N-Gram model (n >= 1).
        """
        if n < 1:
            raise ValueError("N-gram order 'n' must be at least 1.")
        self.n = n
        self.vocab = set()
        self.tokens = self.preprocess(corpus)
        # ngram_counts[k] maps context tuple to Counter of target words for k >= 2
        # ngram_counts[1] maps unigram string to count
        self.ngram_counts = {k: defaultdict(Counter) if k > 1 else Counter() for k in range(1, n + 1)}
        self.total_unigrams = 0
        self.build_model()
    
    def preprocess(self, text):
        """
        Preprocesses text into tokenized sentences with start and end markers.
        """
        sentences = re.split(r'[.!?]+', text.lower())
        tokens = []
        for sent in sentences:
            words = re.findall(r'\b[a-z]+\b', sent)
            if words:
                self.vocab.update(words)
                # Pad with (n-1) start tokens and 1 end token if n > 1
                if self.n > 1:
                    padded = ['<s>'] * (self.n - 1) + words + ['</s>']
                else:
                    padded = words
                tokens.append(padded)
        return tokens
    
    def build_model(self):
        """
        Populates n-gram counts for all orders k from 1 up to self.n.
        """
        for sent in self.tokens:
            # Populate for each order k from 1 to self.n
            for k in range(1, self.n + 1):
                for i in range(len(sent) - k + 1):
                    if k == 1:
                        w = sent[i]
                        self.ngram_counts[1][w] += 1
                        self.total_unigrams += 1
                    else:
                        context = tuple(sent[i : i + k - 1])
                        target = sent[i + k - 1]
                        self.ngram_counts[k][context][target] += 1

    def get_prob(self, context, word):
        """
        Calculate Maximum Likelihood Estimation (MLE) probability P(word | context).
        :param context: Tuple of context words of length n-1 (empty tuple for n=1).
        :param word: Target word string.
        """
        if self.n == 1:
            if self.total_unigrams == 0:
                return 0.0
            return self.ngram_counts[1][word] / self.total_unigrams
        else:
            if not isinstance(context, tuple):
                context = (context,)
            if len(context) != self.n - 1:
                # Truncate or pad context if length doesn't match
                if len(context) > self.n - 1:
                    context = context[-(self.n - 1):]
                else:
                    context = ('<s>',) * (self.n - 1 - len(context)) + context

            ctx_counter = self.ngram_counts[self.n][context]
            ctx_total = sum(ctx_counter.values())
            if ctx_total == 0:
                return 0.0
            return ctx_counter[word] / ctx_total

    def predict_next(self, sentence, top_k=5):
        """
        Predict the top_k most likely next words given a prompt sentence.
        """
        words = re.findall(r'\b[a-z]+\b', sentence.lower())
        if self.n == 1:
            context = ()
        else:
            required_len = self.n - 1
            if len(words) >= required_len:
                context = tuple(words[-required_len:])
            else:
                context = ('<s>',) * (required_len - len(words)) + tuple(words)

        candidates = set(self.ngram_counts[1].keys())
        scores = {}
        for w in candidates:
            if w in ('<s>', '</s>'):
                continue
            p = self.get_prob(context, w)
            if p > 0:
                scores[w] = p
        
        return sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]

    def display_counts_and_probs(self):
        """
        Displays summary of N-gram counts.
        """
        print(f"--- N-Gram Model Summary (N={self.n}) ---")
        print(f"Vocabulary Size: {len(self.vocab)}")
        print(f"Total Unigram Count: {self.total_unigrams}")
        print("Unigram Counts (sample):", dict(list(self.ngram_counts[1].items())[:10]))
        if self.n >= 2:
            print("Bigram Counts (sample):", {k: dict(v) for k, v in list(self.ngram_counts[2].items())[:5]})
        if self.n >= 3:
            print("Trigram Counts (sample):", {k: dict(v) for k, v in list(self.ngram_counts[3].items())[:5]})


if __name__ == '__main__':
    sample_corpus = """
    Natural language processing is a subfield of linguistics, computer science, and artificial intelligence.
    Language processing allows computers to understand human language.
    Natural language models predict the next word in a sentence.
    Artificial intelligence and machine learning power modern natural language processing.
    """
    print("Testing NGramModel (Unigram, Bigram, Trigram)...")
    
    # Train Trigram Model
    model = NGramModel(sample_corpus, n=3)
    model.display_counts_and_probs()

    prompt = "natural language"
    predictions = model.predict_next(prompt, top_k=3)
    print(f"\nNext word predictions for '{prompt}':", predictions)

    ctx = ('natural', 'language')
    target = 'processing'
    prob = model.get_prob(ctx, target)
    print(f"P('{target}' | {ctx}) = {prob:.4f}")


# """
# Compatibility module stub for n-gram.py.
# For standard Python imports, use `from n_gram import NGramModel`.
# """
# from n_gram import NGramModel

# if __name__ == '__main__':
#     sample_corpus = """
#     Natural language processing is a subfield of linguistics, computer science, and artificial intelligence.
#     Language processing allows computers to understand human language.
#     """
#     model = NGramModel(sample_corpus, n=3)
#     model.display_counts_and_probs()