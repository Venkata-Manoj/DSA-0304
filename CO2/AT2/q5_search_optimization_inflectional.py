"""
Question 5: Inflectional Morphology-Based Normalization for Search Optimization
Input words: "create", "creates", "creating"
"""

from typing import Dict, List, Any


class InflectionalNormalizerQ5:
    """
    Inflectional morphology-based normalization engine for search engine optimization.
    Normalizes grammatical variations (tense, aspect, number) to a unified base form
    without altering core lexical semantics.
    """

    def __init__(self):
        self.inflection_rules = {
            "create": {
                "suffix": "None (Null Morpheme - Ø)",
                "grammatical_category": "Base Form (Infinitive / Non-3rd Person Present)",
                "tense_aspect": "Simple Present / Bare Infinitive",
                "extracted_root": "create",
                "normalized": "create"
            },
            "creates": {
                "suffix": "-s",
                "grammatical_category": "Third-Person Singular Present Indicative",
                "tense_aspect": "Simple Present (3rd Person)",
                "extracted_root": "create",
                "normalized": "create"
            },
            "creating": {
                "suffix": "-ing",
                "grammatical_category": "Present Participle / Gerund",
                "tense_aspect": "Continuous/Progressive Aspect",
                "extracted_root": "create",
                "normalized": "create"
            }
        }

    def strip_and_normalize(self, word: str) -> Dict[str, Any]:
        """Applies inflectional rules and morphological restoration (e.g., e-deletion rule)."""
        word_lower = word.lower()
        if word_lower in self.inflection_rules:
            info = self.inflection_rules[word_lower]
            return {
                "original_word": word,
                "identified_suffix": info["suffix"],
                "grammatical_category": info["grammatical_category"],
                "tense_aspect": info["tense_aspect"],
                "extracted_root": info["extracted_root"],
                "normalized_base_form": info["normalized"],
                "final_normalized_repr": f"SEARCH_INDEX_KEY['{info['normalized']}']"
            }
        else:
            # Algorithmic fallback rule for inflectional -s and -ing
            if word_lower.endswith("ing"):
                stem = word_lower[:-3]
                root = stem + "e"  # restore silent e
                suffix = "-ing"
                category = "Present Participle (Rule-based)"
            elif word_lower.endswith("s"):
                root = word_lower[:-1]
                suffix = "-s"
                category = "3rd Person Singular (Rule-based)"
            else:
                root = word_lower
                suffix = "None"
                category = "Base Form"

            return {
                "original_word": word,
                "identified_suffix": suffix,
                "grammatical_category": category,
                "tense_aspect": "General Inflection",
                "extracted_root": root,
                "normalized_base_form": root,
                "final_normalized_repr": f"SEARCH_INDEX_KEY['{root}']"
            }

    def process_words(self, words: List[str]) -> List[Dict[str, Any]]:
        return [self.strip_and_normalize(w) for w in words]

    def generate_report(self, results: List[Dict[str, Any]]) -> str:
        """Generates a structured report for search optimization & retrieval."""
        header = f"{'Original Word':<15} | {'Identified Suffix':<22} | {'Grammatical Category':<38} | {'Extracted Root':<15} | {'Normalized Base':<16}"
        divider = "-" * len(header)
        rows = [header, divider]

        for r in results:
            row = (
                f"{r['original_word']:<15} | "
                f"{r['identified_suffix']:<22} | "
                f"{r['grammatical_category']:<38} | "
                f"{r['extracted_root']:<15} | "
                f"{r['normalized_base_form']:<16}"
            )
            rows.append(row)

        report = "\n".join(rows)

        detailed_section = "\n\n=== INFLECTIONAL ANALYSIS & SEARCH INDEX MAPPING ===\n"
        for r in results:
            detailed_section += (
                f"\n• Query Variant         : '{r['original_word']}'\n"
                f"  - Grammatical Suffix   : {r['identified_suffix']}\n"
                f"  - Feature Class        : {r['grammatical_category']}\n"
                f"  - Tense / Aspect       : {r['tense_aspect']}\n"
                f"  - Extracted Root       : {r['extracted_root']}\n"
                f"  - Normalized Base Form : '{r['normalized_base_form']}'\n"
                f"  - Index Representation : {r['final_normalized_repr']}\n"
            )

        return report + detailed_section


def main():
    words = ["create", "creates", "creating"]
    normalizer = InflectionalNormalizerQ5()
    results = normalizer.process_words(words)

    print("=========================================================================================")
    print(" Q5: INFLECTIONAL MORPHOLOGY NORMALIZATION REPORT FOR SEARCH OPTIMIZATION ")
    print("=========================================================================================\n")
    print(normalizer.generate_report(results))


if __name__ == "__main__":
    main()
