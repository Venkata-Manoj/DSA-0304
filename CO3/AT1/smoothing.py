import re
import math
from n_gram import NGramModel

class SmoothedNGram(NGramModel):
    def __init__(self, corpus, lambdas=(0.1, 0.3, 0.6)):
        """
        Initialize Smoothed N-Gram model with Linear Interpolation weights.
        :param corpus: Text data for building model.
        :param lambdas: Tuple of interpolation coefficients (λ1, λ2, λ3) summing to 1.
        """
        super().__init__(corpus, n=3)
        total_lambda = sum(lambdas)
        if total_lambda == 0:
            self.lambdas = (1/3, 1/3, 1/3)
        else:
            self.lambdas = tuple(l / total_lambda for l in lambdas)

    def prob_backoff(self, context, word, alpha=0.4):
        """
        Calculate probability using Stupid Backoff (with discount alpha).
        """
        if not isinstance(context, tuple):
            context = (context,)
        if len(context) < 2:
            context = ('<s>',) * (2 - len(context)) + context

        trigram = (context[-2], context[-1])
        bigram = (context[-1],)

        # 1. Try Trigram count
        tri_count = self.ngram_counts[3][trigram][word]
        tri_ctx_total = sum(self.ngram_counts[3][trigram].values())
        if tri_count > 0 and tri_ctx_total > 0:
            return tri_count / tri_ctx_total

        # 2. Backoff to Bigram count
        bi_count = self.ngram_counts[2][bigram][word]
        bi_ctx_total = sum(self.ngram_counts[2][bigram].values())
        if bi_count > 0 and bi_ctx_total > 0:
            return alpha * (bi_count / bi_ctx_total)

        # 3. Backoff to Unigram count
        uni_count = self.ngram_counts[1][word]
        if self.total_unigrams > 0:
            return (alpha ** 2) * (uni_count / self.total_unigrams)

        return 1e-10

    def prob_interpolated(self, context, word):
        """
        Calculate Linear Interpolation probability across unigram, bigram, and trigram levels.
        P(w|w1,w2) = λ1*P(w) + λ2*P(w|w2) + λ3*P(w|w1,w2)
        """
        if not isinstance(context, tuple):
            context = (context,)
        if len(context) < 2:
            context = ('<s>',) * (2 - len(context)) + context

        # Unigram prob P1(w)
        p1 = self.ngram_counts[1][word] / self.total_unigrams if self.total_unigrams > 0 else 0.0

        # Bigram prob P2(w|w2)
        bigram_ctx = (context[-1],)
        bi_ctx_total = sum(self.ngram_counts[2][bigram_ctx].values())
        p2 = self.ngram_counts[2][bigram_ctx][word] / bi_ctx_total if bi_ctx_total > 0 else 0.0

        # Trigram prob P3(w|w1,w2)
        trigram_ctx = (context[-2], context[-1])
        tri_ctx_total = sum(self.ngram_counts[3][trigram_ctx].values())
        p3 = self.ngram_counts[3][trigram_ctx][word] / tri_ctx_total if tri_ctx_total > 0 else 0.0

        return self.lambdas[0] * p1 + self.lambdas[1] * p2 + self.lambdas[2] * p3

    def prob_laplace(self, context, word, k=1.0):
        """
        Calculate Add-k (Laplace/Lidstone) smoothed probability.
        P(w|ctx) = (Count(ctx, w) + k) / (Count(ctx) + k * |V|)
        """
        if not isinstance(context, tuple):
            context = (context,)
        if len(context) < 2:
            context = ('<s>',) * (2 - len(context)) + context

        trigram_ctx = (context[-2], context[-1])
        tri_count = self.ngram_counts[3][trigram_ctx][word]
        tri_ctx_total = sum(self.ngram_counts[3][trigram_ctx].values())
        vocab_size = max(1, len(self.vocab))

        return (tri_count + k) / (tri_ctx_total + k * vocab_size)

    def predict(self, sentence, method='interpolated', top_k=5):
        """
        Predict top_k next words using the specified smoothing method ('interpolated', 'backoff', 'laplace').
        """
        words = re.findall(r'\b[a-z]+\b', sentence.lower())
        if len(words) >= 2:
            context = (words[-2], words[-1])
        elif len(words) == 1:
            context = ('<s>', words[0])
        else:
            context = ('<s>', '<s>')

        candidates = set(self.ngram_counts[1].keys())
        scores = {}
        for w in candidates:
            if w in ('<s>', '</s>'):
                continue
            if method == 'backoff':
                p = self.prob_backoff(context, w)
            elif method == 'laplace':
                p = self.prob_laplace(context, w)
            else:
                p = self.prob_interpolated(context, w)
            scores[w] = p
            
        return sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]


if __name__ == '__main__':
    sample_corpus = """
    Natural language processing is a subfield of linguistics, computer science, and artificial intelligence.
    Language processing allows computers to understand human language.
    Natural language models predict the next word in a sentence.
    Artificial intelligence and machine learning power modern natural language processing.
    """
    print("Testing SmoothedNGram (Interpolation, Backoff, Laplace)...")
    smoothed_model = SmoothedNGram(sample_corpus, lambdas=(0.1, 0.3, 0.6))
    
    prompt = "natural language"
    for m in ['interpolated', 'backoff', 'laplace']:
        preds = smoothed_model.predict(prompt, method=m, top_k=3)
        print(f"Top predictions for '{prompt}' using [{m}]:", preds)