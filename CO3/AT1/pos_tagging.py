import nltk
from collections import defaultdict, Counter
import math

# Attempt to import brown corpus safely; fallback if not available
try:
    from nltk.corpus import brown
except ImportError:
    brown = None

class RuleBasedTagger:
    def __init__(self):
        """
        Initialize Lexicon and Morphological Rules.
        """
        self.lexicon = {}  # word -> list of tags
        self.rules = []    # list of (condition_func, tag)
        self.default = 'NN'
        self.build_lexicon()
        self.build_rules()
    
    def build_lexicon(self):
        # Sample high-frequency lexicon
        self.lexicon = {
            'the': ['DT'], 'a': ['DT'], 'an': ['DT'],
            'run': ['VB', 'NN'], 'runs': ['VBZ', 'NNS'],
            'running': ['VBG'], 'ran': ['VBD'],
            'big': ['JJ'], 'bigger': ['JJR'], 'biggest': ['JJS'],
            'quickly': ['RB'], 'slowly': ['RB'],
            'he': ['PRP'], 'she': ['PRP'], 'it': ['PRP'], 'they': ['PRP'],
            'is': ['VBZ'], 'are': ['VBP'], 'was': ['VBD'], 'were': ['VBD'],
            'and': ['CC'], 'or': ['CC'], 'but': ['CC'],
            'in': ['IN'], 'on': ['IN'], 'at': ['IN'], 'with': ['IN'],
            'cat': ['NN'], 'dogs': ['NNS'], 'apple': ['NN'],
        }
    
    def build_rules(self):
        # Morphological suffix rules
        self.rules.append((lambda w: w.endswith('ing'), 'VBG'))
        self.rules.append((lambda w: w.endswith('ed'), 'VBD'))
        self.rules.append((lambda w: w.endswith('ly'), 'RB'))
        self.rules.append((lambda w: w.endswith('s') and not w.endswith('ss'), 'NNS'))
        self.rules.append((lambda w: w.endswith('able') or w.endswith('ible'), 'JJ'))
        self.rules.append((lambda w: w.endswith('ment') or w.endswith('tion'), 'NN'))
    
    def tag(self, sentence):
        """
        Tags words using lexicon lookup, morphological rules, and default fallback.
        """
        words = sentence.lower().split() if isinstance(sentence, str) else [w.lower() for w in sentence]
        tags = []
        for w in words:
            tag = None
            if w in self.lexicon:
                tag = self.lexicon[w][0]
            else:
                for cond, t in self.rules:
                    if cond(w):
                        tag = t
                        break
                if tag is None:
                    tag = self.default
            tags.append((w, tag))
        return tags


class StochasticTagger:
    def __init__(self, tagged_sentences, smoothing_alpha=1e-5):
        """
        HMM-based Stochastic Tagger using Viterbi decoding.
        :param tagged_sentences: List of list of (word, tag) tuples.
        :param smoothing_alpha: Epsilon value for Out-Of-Vocabulary (OOV) smoothing.
        """
        self.transition = defaultdict(Counter)
        self.emission = defaultdict(Counter)
        self.tag_counts = Counter()
        self.vocab = set()
        self.tags = set()
        self.smoothing_alpha = smoothing_alpha
        self.train(tagged_sentences)
    
    def train(self, tagged_sentences):
        """
        Train HMM transition and emission probability counts from tagged corpus.
        """
        for sent in tagged_sentences:
            prev = '<s>'
            self.tag_counts[prev] += 1
            for item in sent:
                if len(item) != 2:
                    continue
                word, tag = item[0].lower(), item[1]
                self.tags.add(tag)
                self.vocab.add(word)
                self.emission[tag][word] += 1
                self.transition[prev][tag] += 1
                self.tag_counts[tag] += 1
                prev = tag
            self.transition[prev]['</s>'] += 1
            self.tag_counts['</s>'] += 1
    
    def _get_trans_prob(self, prev_tag, curr_tag):
        total = self.tag_counts[prev_tag]
        if total == 0:
            return 1.0 / (len(self.tags) + 1)
        count = self.transition[prev_tag].get(curr_tag, 0)
        return (count + self.smoothing_alpha) / (total + self.smoothing_alpha * (len(self.tags) + 1))

    def _get_emit_prob(self, tag, word):
        total = self.tag_counts[tag]
        if total == 0:
            return 1.0 / max(1, len(self.vocab))
        count = self.emission[tag].get(word, 0)
        # Add-smoothing for emission (handles unseen words)
        vocab_size = len(self.vocab) if self.vocab else 1
        return (count + self.smoothing_alpha) / (total + self.smoothing_alpha * vocab_size)

    def viterbi(self, sentence):
        """
        Decode optimal POS sequence using the Viterbi algorithm with explicit backpointers.
        """
        words = sentence.lower().split() if isinstance(sentence, str) else [w.lower() for w in sentence]
        if not words:
            return []

        T = len(words)
        V = [{} for _ in range(T)]
        backpointer = [{} for _ in range(T)]
        tags_list = list(self.tags)

        if not tags_list:
            return [(w, 'NN') for w in words]

        # Initialization step (t = 0)
        for tag in tags_list:
            trans = self._get_trans_prob('<s>', tag)
            emit = self._get_emit_prob(tag, words[0])
            V[0][tag] = math.log(trans) + math.log(emit)
            backpointer[0][tag] = None

        # Recursion step (t = 1 to T-1)
        for t in range(1, T):
            w = words[t]
            for curr_tag in tags_list:
                best_prob = -float('inf')
                best_prev = tags_list[0]
                emit = self._get_emit_prob(curr_tag, w)
                log_emit = math.log(emit)

                for prev_tag in tags_list:
                    trans = self._get_trans_prob(prev_tag, curr_tag)
                    prob = V[t-1][prev_tag] + math.log(trans) + log_emit
                    if prob > best_prob:
                        best_prob = prob
                        best_prev = prev_tag

                V[t][curr_tag] = best_prob
                backpointer[t][curr_tag] = best_prev

        # Termination step
        best_last_tag = max(tags_list, key=lambda tag: V[T-1][tag])
        
        # Backtracking using explicit backpointer matrix
        path = [best_last_tag]
        for t in range(T - 1, 0, -1):
            best_last_tag = backpointer[t][best_last_tag]
            path.append(best_last_tag)
        
        path.reverse()
        return list(zip(words, path))

    def evaluate(self, test_tagged_sentences):
        """
        Evaluate POS tagger accuracy on a list of tagged test sentences.
        """
        correct = 0
        total = 0
        for sent in test_tagged_sentences:
            words = [item[0] for item in sent]
            gold_tags = [item[1] for item in sent]
            pred_tags = [tag for _, tag in self.viterbi(words)]
            for g, p in zip(gold_tags, pred_tags):
                if g == p:
                    correct += 1
                total += 1
        return correct / total if total > 0 else 0.0


class TransformationBasedTagger:
    def __init__(self, initial_tagger, training_data=None):
        """
        Transformation-Based (Brill) Tagger.
        :param initial_tagger: Baseline tagger instance (e.g. RuleBasedTagger or StochasticTagger).
        :param training_data: Optional tagged sentences for rule learning.
        """
        self.initial_tagger = initial_tagger
        self.rules = []  # list of (trigger_type, target_old_tag, new_tag, trigger_condition_tags)
        self.learn_rules(training_data)
    
    def learn_rules(self, training_data=None):
        """
        Define contextual transformation rules (or learn from error analysis).
        """
        # Rule 1: Change NN to VB if preceding tag is PRP (pronoun) or AUX/MD
        self.rules.append(('prev_tag', 'NN', 'VB', ['PRP', 'PRP$', 'MD', 'AUX']))
        # Rule 2: Change VB to VBG if following tag is IN (preposition)
        self.rules.append(('next_tag', 'VB', 'VBG', ['IN']))
        # Rule 3: Change NN to JJ if next tag is NN or NNS
        self.rules.append(('next_tag', 'NN', 'JJ', ['NN', 'NNS']))

    def tag(self, sentence, max_iter=5):
        """
        Tags sentence initially, then applies contextual transformations iteratively.
        """
        tags = list(self.initial_tagger.tag(sentence))
        if not tags:
            return []

        # Convert to mutable list of (word, tag)
        tags = [list(t) for t in tags]

        iter_count = 0
        changed = True
        while changed and iter_count < max_iter:
            changed = False
            iter_count += 1
            for i in range(len(tags)):
                word, tag = tags[i]
                for rule_type, old_t, new_t, cond_tags in self.rules:
                    if tag == old_t:
                        if rule_type == 'prev_tag' and i > 0:
                            if tags[i-1][1] in cond_tags:
                                tags[i][1] = new_t
                                changed = True
                        elif rule_type == 'next_tag' and i < len(tags) - 1:
                            if tags[i+1][1] in cond_tags:
                                tags[i][1] = new_t
                                changed = True

        return [(w, t) for w, t in tags]


if __name__ == '__main__':
    print("Initializing POS Taggers...")
    
    # 1. Rule-Based Tagger
    rule_tagger = RuleBasedTagger()
    sample_sentence = "The running cat runs quickly and eats an apple in the garden"
    print("\n[Rule-Based Tagger Results]:")
    print(rule_tagger.tag(sample_sentence))

    # 2. Stochastic HMM Viterbi Tagger
    sample_corpus = [
        [('the', 'DT'), ('cat', 'NN'), ('runs', 'VBZ'), ('quickly', 'RB')],
        [('a', 'DT'), ('dog', 'NN'), ('ran', 'VBD'), ('in', 'IN'), ('the', 'DT'), ('park', 'NN')],
        [('he', 'PRP'), ('is', 'VBZ'), ('running', 'VBG'), ('fast', 'RB')],
        [('she', 'PRP'), ('eats', 'VBZ'), ('an', 'DT'), ('apple', 'NN')],
    ]

    # Try downloading or using Brown corpus if available
    try:
        nltk.download('brown', quiet=True)
        brown_sents = brown.tagged_sents(categories='news')[:200]
        if brown_sents:
            train_data = brown_sents[:160]
            test_data = brown_sents[160:200]
            print(f"\nLoaded {len(brown_sents)} sentences from NLTK Brown corpus.")
        else:
            train_data, test_data = sample_corpus, sample_corpus
    except Exception as e:
        print(f"\nUsing sample corpus (NLTK Brown unavailable: {e})")
        train_data, test_data = sample_corpus, sample_corpus

    stochastic_tagger = StochasticTagger(train_data)
    print("\n[Stochastic HMM Viterbi Tagger Results]:")
    print(stochastic_tagger.viterbi("The cat runs quickly"))

    accuracy = stochastic_tagger.evaluate(test_data)
    print(f"Stochastic Tagger Evaluation Accuracy: {accuracy * 100:.2f}%")

    # 3. Transformation-Based (Brill) Tagger
    tbt_tagger = TransformationBasedTagger(rule_tagger)
    print("\n[Transformation-Based Tagger Results]:")
    print(tbt_tagger.tag("he run in the park"))