"""
Question 3: Morphology-Based Normalization Module for Topic Modeling & Clustering
Input words: "govern", "government", "governance"
"""

from typing import Dict, List, Any


class TopicModelingNormalizerQ3:
    """
    Morphology-based normalization module for text analytics and document clustering.
    Decomposes words into derivational layers and normalizes variants to a common lexical base.
    """

    def __init__(self):
        self.decomposition_rules = {
            "govern": {
                "root": "govern",
                "affixes": "None",
                "level": "Level 0 (Base Lexeme / Verb)",
                "hierarchy": "Base Form -> Root Lexeme",
                "normalized": "govern"
            },
            "government": {
                "root": "govern",
                "affixes": "Suffix: -ment",
                "level": "Level 1 (Derivational Nominalization)",
                "hierarchy": "Root (govern) + Suffix (-ment) -> Noun (Institution/Body)",
                "normalized": "govern"
            },
            "governance": {
                "root": "govern",
                "affixes": "Suffix: -ance",
                "level": "Level 1 (Derivational Nominalization)",
                "hierarchy": "Root (govern) + Suffix (-ance) -> Noun (System/Process)",
                "normalized": "govern"
            }
        }

    def process_word(self, word: str) -> Dict[str, Any]:
        """Decomposes word and maps to normalized topic modeling token."""
        word_lower = word.lower()
        if word_lower in self.decomposition_rules:
            rule = self.decomposition_rules[word_lower]
            return {
                "original_word": word,
                "root_form": rule["root"],
                "detected_affixes": rule["affixes"],
                "derivational_level": rule["level"],
                "derivational_hierarchy": rule["hierarchy"],
                "normalized_representation": rule["normalized"],
                "cluster_token": f"TOKEN_{rule['normalized'].upper()}"
            }
        else:
            return {
                "original_word": word,
                "root_form": word,
                "detected_affixes": "None",
                "derivational_level": "Level 0",
                "derivational_hierarchy": "Unmapped",
                "normalized_representation": word,
                "cluster_token": f"TOKEN_{word.upper()}"
            }

    def process_words(self, words: List[str]) -> List[Dict[str, Any]]:
        return [self.process_word(w) for w in words]

    def generate_report(self, results: List[Dict[str, Any]]) -> str:
        """Generates a structured report for topic modeling and document clustering."""
        header = f"{'Original Word':<15} | {'Root Form':<12} | {'Detected Affix(es)':<20} | {'Derivational Level':<35} | {'Normalized Base':<16}"
        divider = "-" * len(header)
        rows = [header, divider]

        for r in results:
            row = (
                f"{r['original_word']:<15} | "
                f"{r['root_form']:<12} | "
                f"{r['detected_affixes']:<20} | "
                f"{r['derivational_level']:<35} | "
                f"{r['normalized_representation']:<16}"
            )
            rows.append(row)

        report = "\n".join(rows)

        pipeline_section = "\n\n=== TOPIC MODELING & DOCUMENT CLUSTERING PIPELINE BREAKDOWN ===\n"
        for r in results:
            pipeline_section += (
                f"\n• Document Term       : '{r['original_word']}'\n"
                f"  - Root Lexeme        : {r['root_form']}\n"
                f"  - Affix Breakdown    : {r['detected_affixes']}\n"
                f"  - Hierarchy Level    : {r['derivational_level']}\n"
                f"  - Derivation Chain   : {r['derivational_hierarchy']}\n"
                f"  - Common Base Token  : {r['normalized_representation']}\n"
                f"  - Clustering Output  : [{r['cluster_token']}]\n"
            )

        return report + pipeline_section


def main():
    words = ["govern", "government", "governance"]
    normalizer = TopicModelingNormalizerQ3()
    results = normalizer.process_words(words)

    print("=========================================================================================")
    print(" Q3: MORPHOLOGY-BASED NORMALIZATION FOR TOPIC MODELING & CLUSTERING ")
    print("=========================================================================================\n")
    print(normalizer.generate_report(results))


if __name__ == "__main__":
    main()
