import re
import math
from n_gram import NGramModel
from smoothing import SmoothedNGram

class EntropyEvaluator:
    def __init__(self, train_corpus):
        """
        Initialize Language Models (Unigram, Bigram, Trigram, Smoothed) trained on corpus.
        :param train_corpus: Input training text.
        """
        self.model_uni = NGramModel(train_corpus, n=1)
        self.model_bi = NGramModel(train_corpus, n=2)
        self.model_tri = NGramModel(train_corpus, n=3)
        # Smoothed model using linear interpolation
        self.smoothed = SmoothedNGram(train_corpus, lambdas=(0.1, 0.3, 0.6))
    
    def sentence_log_prob(self, sentence, model, smoothed=False):
        """
        Calculate cross-entropy per word for a given sentence.
        Cross Entropy H(S) = -1/N * sum(log2 P(w_i | context))
        """
        words = re.findall(r'\b[a-z]+\b', sentence.lower())
        N = len(words)
        if N == 0:
            return 0.0
        
        log_p = 0.0
        n = model.n
        for i, w in enumerate(words):
            if n == 1:
                context = ()
            else:
                required_len = n - 1
                if i >= required_len:
                    context = tuple(words[i - required_len : i])
                else:
                    context = ('<s>',) * (required_len - i) + tuple(words[:i])

            if smoothed:
                p = self.smoothed.prob_interpolated(context, w)
            else:
                p = model.get_prob(context, w)

            # Avoid log2(0) by clamping zero probability to a small epsilon (1e-10)
            if p <= 0:
                p = 1e-10
            
            log_p += math.log2(p)

        return -log_p / N  # Cross-entropy per word in bits

    def evaluate(self, test_corpus):
        """
        Evaluate cross-entropy and perplexity across test corpus sentences for all models.
        """
        sentences = re.split(r'[.!?]+', test_corpus.lower())
        entropies = {'uni': [], 'bi': [], 'tri': [], 'smoothed': []}

        for sent in sentences:
            words = re.findall(r'\b[a-z]+\b', sent)
            if len(words) < 2:
                continue
            entropies['uni'].append(self.sentence_log_prob(sent, self.model_uni))
            entropies['bi'].append(self.sentence_log_prob(sent, self.model_bi))
            entropies['tri'].append(self.sentence_log_prob(sent, self.model_tri))
            entropies['smoothed'].append(self.sentence_log_prob(sent, self.model_tri, smoothed=True))

        print("\n=== Model Evaluation (Cross-Entropy & Perplexity) ===")
        for k in ['uni', 'bi', 'tri', 'smoothed']:
            if entropies[k]:
                avg_entropy = sum(entropies[k]) / len(entropies[k])
                perplexity = 2 ** avg_entropy
                print(f"Model [{k:8s}] -> Average Cross-Entropy: {avg_entropy:6.3f} bits/word | Perplexity: {perplexity:8.2f}")
            else:
                print(f"Model [{k:8s}] -> No valid sentences to evaluate.")


if __name__ == '__main__':
    train_text = """
    Natural language processing is a subfield of linguistics, computer science, and artificial intelligence.
    Language processing allows computers to understand human language.
    Natural language models predict the next word in a sentence.
    Artificial intelligence and machine learning power modern natural language processing.
    """

    test_text = """
    Language models predict the next word using machine learning algorithms.
    Computers understand human language through natural language processing.
    """

    print("Evaluating N-Gram and Smoothed Language Models...")
    evaluator = EntropyEvaluator(train_text)
    evaluator.evaluate(test_text)