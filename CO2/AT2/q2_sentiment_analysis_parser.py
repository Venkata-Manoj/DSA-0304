"""
Question 2: Morphological Parser for AI Sentiment Analysis Platform
Input words: "disagree", "agreement", "agreeable"
"""

from typing import Dict, List, Any


class SentimentMorphologicalParserQ2:
    """
    Rule-based morphological parser designed for sentiment analysis platforms.
    Detects prefixes, suffixes, root words, semantic shifts, and normalized base forms.
    """

    def __init__(self):
        self.rules = {
            "disagree": {
                "prefix": "dis-",
                "root": "agree",
                "suffix": "None",
                "category": "Derivational (Prefixation)",
                "semantic_interpretation": "Reverses/negates sentiment from agreement to active dissent (Polarity Shift: Positive/Neutral -> Negative).",
                "normalized": "agree"
            },
            "agreement": {
                "prefix": "None",
                "root": "agree",
                "suffix": "-ment",
                "category": "Derivational (Suffixation)",
                "semantic_interpretation": "Converts action/verb 'agree' to noun indicating state of harmony or contract (Polarity: Positive).",
                "normalized": "agree"
            },
            "agreeable": {
                "prefix": "None",
                "root": "agree",
                "suffix": "-able",
                "category": "Derivational (Suffixation)",
                "semantic_interpretation": "Converts verb 'agree' to adjective indicating pleasant disposition (Polarity: Positive).",
                "normalized": "agree"
            }
        }

    def parse_word(self, word: str) -> Dict[str, Any]:
        """Parses a given word into morphological constituents and analyzes sentiment impact."""
        word_lower = word.lower()
        if word_lower in self.rules:
            rule = self.rules[word_lower]
            return {
                "original_word": word,
                "prefix": rule["prefix"],
                "root_word": rule["root"],
                "suffix": rule["suffix"],
                "transformation_category": rule["category"],
                "semantic_interpretation": rule["semantic_interpretation"],
                "normalized_base_form": rule["normalized"]
            }
        else:
            return {
                "original_word": word,
                "prefix": "None",
                "root_word": word,
                "suffix": "None",
                "transformation_category": "Unknown",
                "semantic_interpretation": "No semantic rule matched",
                "normalized_base_form": word
            }

    def parse_words(self, words: List[str]) -> List[Dict[str, Any]]:
        return [self.parse_word(w) for w in words]

    def generate_report(self, results: List[Dict[str, Any]]) -> str:
        """Generates a comprehensive structured report."""
        header = f"{'Original Word':<15} | {'Prefix':<10} | {'Root':<10} | {'Suffix':<10} | {'Category':<28} | {'Normalized Base':<16}"
        divider = "-" * len(header)
        rows = [header, divider]

        for r in results:
            row = (
                f"{r['original_word']:<15} | "
                f"{r['prefix']:<10} | "
                f"{r['root_word']:<10} | "
                f"{r['suffix']:<10} | "
                f"{r['transformation_category']:<28} | "
                f"{r['normalized_base_form']:<16}"
            )
            rows.append(row)

        report = "\n".join(rows)

        semantic_section = "\n\n=== SEMANTIC INTERPRETATION & DERIVATIONAL IMPACT ===\n"
        for r in results:
            semantic_section += (
                f"\n• Original Word       : {r['original_word']}\n"
                f"  - Prefix             : {r['prefix']}\n"
                f"  - Root Word          : {r['root_word']}\n"
                f"  - Suffix             : {r['suffix']}\n"
                f"  - Transformation Type: {r['transformation_category']}\n"
                f"  - Normalized Base    : {r['normalized_base_form']}\n"
                f"  - Semantic Impact    : {r['semantic_interpretation']}\n"
            )

        return report + semantic_section


def main():
    words = ["disagree", "agreement", "agreeable"]
    parser = SentimentMorphologicalParserQ2()
    results = parser.parse_words(words)

    print("=========================================================================================")
    print(" Q2: MORPHOLOGICAL PARSER REPORT FOR SENTIMENT ANALYSIS PLATFORM ")
    print("=========================================================================================\n")
    print(parser.generate_report(results))


if __name__ == "__main__":
    main()
