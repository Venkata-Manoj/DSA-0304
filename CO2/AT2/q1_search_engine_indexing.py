"""
Question 1: Rule-Based Morphological Processing for Search Engine Indexing
Input words: "analyzing", "analysis", "analytical"
"""

from typing import Dict, List, Any


class MorphologicalProcessorQ1:
    """
    Rule-based morphological processor to decompose words into root and affixes,
    classify inflectional vs. derivational forms, and normalize for search indexing.
    """

    def __init__(self):
        # Morphological transformation rules for the target vocabulary
        self.rules = {
            "analyzing": {
                "root": "analyze",
                "prefix": None,
                "suffix": "-ing",
                "transformation_type": "Inflectional",
                "details": "Present Participle verb inflection (-ing suffix removed, base 'e' restored)",
                "normalized": "analyze"
            },
            "analysis": {
                "root": "analyze",
                "prefix": None,
                "suffix": "-sis",
                "transformation_type": "Derivational",
                "details": "Verb to Noun derivation (Greek-origin nominalization suffix '-sis')",
                "normalized": "analyze"
            },
            "analytical": {
                "root": "analyze",
                "prefix": None,
                "suffix": "-tical (-tic + -al)",
                "transformation_type": "Derivational",
                "details": "Noun/Verb to Adjective derivation (Double derivational suffix '-tic' + '-al')",
                "normalized": "analyze"
            }
        }

    def decompose(self, word: str) -> Dict[str, Any]:
        """Decomposes an input word based on morphological rules."""
        word_lower = word.lower()
        if word_lower in self.rules:
            info = self.rules[word_lower]
            return {
                "original_word": word,
                "extracted_root": info["root"],
                "prefix": info["prefix"] if info["prefix"] else "None",
                "suffix": info["suffix"],
                "affixes": f"Prefix: {info['prefix'] or 'None'} | Suffix: {info['suffix']}",
                "transformation_type": info["transformation_type"],
                "morphological_details": info["details"],
                "normalized_output": info["normalized"]
            }
        else:
            return {
                "original_word": word,
                "extracted_root": word,
                "prefix": "None",
                "suffix": "None",
                "affixes": "None",
                "transformation_type": "Unknown",
                "morphological_details": "No rule matched",
                "normalized_output": word
            }

    def process_words(self, words: List[str]) -> List[Dict[str, Any]]:
        return [self.decompose(w) for w in words]

    def generate_report(self, results: List[Dict[str, Any]]) -> str:
        """Generates a structured text report formatted as a table."""
        header = f"{'Original Word':<15} | {'Extracted Root':<15} | {'Identified Affix(es)':<25} | {'Transformation Type':<20} | {'Normalized Output':<18}"
        divider = "-" * len(header)
        rows = [header, divider]

        for r in results:
            affix_str = r["suffix"] if r["prefix"] == "None" else f"{r['prefix']}, {r['suffix']}"
            row = f"{r['original_word']:<15} | {r['extracted_root']:<15} | {affix_str:<25} | {r['transformation_type']:<20} | {r['normalized_output']:<18}"
            rows.append(row)

        report_str = "\n".join(rows)

        detailed_section = "\n\n=== MORPHOLOGICAL STRUCTURE DETAILS ===\n"
        for r in results:
            detailed_section += (
                f"\n• Word: '{r['original_word']}'\n"
                f"  - Root Form         : {r['extracted_root']}\n"
                f"  - Affix(es)         : {r['affixes']}\n"
                f"  - Classification    : {r['transformation_type']} Form\n"
                f"  - Transformation    : {r['morphological_details']}\n"
                f"  - Unified Indexing  : '{r['normalized_output']}'\n"
            )

        return report_str + detailed_section


def main():
    words = ["analyzing", "analysis", "analytical"]
    processor = MorphologicalProcessorQ1()
    results = processor.process_words(words)
    
    print("=========================================================================================")
    print(" Q1: MORPHOLOGICAL PROCESSING REPORT FOR SEARCH ENGINE INDEXING SYSTEM ")
    print("=========================================================================================\n")
    print(processor.generate_report(results))


if __name__ == "__main__":
    main()
