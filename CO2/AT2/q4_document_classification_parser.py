"""
Question 4: Morphological Parsing & Normalization for Document Classification
Input words: "activate", "activation", "reactivation"
"""

from typing import Dict, List, Any


class DocumentClassificationParserQ4:
    """
    Rule-based morphological parser and normalizer for document classification
    and semantic indexing systems.
    """

    def __init__(self):
        self.rules = {
            "activate": {
                "prefix": "None",
                "root": "activate",
                "base_root": "act",
                "suffix": "None",
                "pos_tag": "Verb",
                "derivational_sequence": "act (Noun/Verb) -> active (Adj) -> activate (Verb)",
                "class_semantic_effect": "Base verbal action; signifies initiating or starting a state/process.",
                "normalized": "activate"
            },
            "activation": {
                "prefix": "None",
                "root": "activate",
                "base_root": "act",
                "suffix": "-ion",
                "pos_tag": "Noun",
                "derivational_sequence": "act -> active -> activate -> activation (Nominalization)",
                "class_semantic_effect": "Verb to Noun shift via '-ion'; transforms active event into process/state entity.",
                "normalized": "activate"
            },
            "reactivation": {
                "prefix": "re-",
                "root": "activate",
                "base_root": "act",
                "suffix": "-ion",
                "pos_tag": "Noun",
                "derivational_sequence": "re- (Prefix) + [act -> active -> activate] -> activation -> reactivation",
                "class_semantic_effect": "Prefix 're-' adds repetitive aspect (again/restoration); Suffix '-ion' nominalizes action.",
                "normalized": "activate"
            }
        }

    def parse(self, word: str) -> Dict[str, Any]:
        """Parses word into prefix, root, suffix, and tracks derivational transformations."""
        word_lower = word.lower()
        if word_lower in self.rules:
            info = self.rules[word_lower]
            return {
                "original_word": word,
                "prefix": info["prefix"],
                "root_word": info["root"],
                "base_primitive": info["base_root"],
                "suffix": info["suffix"],
                "word_class": info["pos_tag"],
                "derivational_sequence": info["derivational_sequence"],
                "effect_on_class_meaning": info["class_semantic_effect"],
                "normalized_base_form": info["normalized"],
                "final_parsed_repr": f"[PREFIX: {info['prefix']}] + [ROOT: {info['root']}] + [SUFFIX: {info['suffix']}]"
            }
        else:
            return {
                "original_word": word,
                "prefix": "None",
                "root_word": word,
                "base_primitive": word,
                "suffix": "None",
                "word_class": "Unknown",
                "derivational_sequence": f"Root ({word})",
                "effect_on_class_meaning": "No rule applied",
                "normalized_base_form": word,
                "final_parsed_repr": f"[ROOT: {word}]"
            }

    def parse_words(self, words: List[str]) -> List[Dict[str, Any]]:
        return [self.parse(w) for w in words]

    def generate_report(self, results: List[Dict[str, Any]]) -> str:
        """Generates structured report for document classification and indexing."""
        header = f"{'Original Word':<15} | {'Prefix':<8} | {'Root Word':<10} | {'Suffix':<8} | {'POS':<6} | {'Normalized Base':<16} | {'Parsed Representation':<40}"
        divider = "-" * len(header)
        rows = [header, divider]

        for r in results:
            row = (
                f"{r['original_word']:<15} | "
                f"{r['prefix']:<8} | "
                f"{r['root_word']:<10} | "
                f"{r['suffix']:<8} | "
                f"{r['word_class']:<6} | "
                f"{r['normalized_base_form']:<16} | "
                f"{r['final_parsed_repr']:<40}"
            )
            rows.append(row)

        report = "\n".join(rows)

        detailed_section = "\n\n=== DERIVATIONAL TRANSFORMATION & SEMANTIC INDEXING REPORT ===\n"
        for r in results:
            detailed_section += (
                f"\n• Word Entry             : '{r['original_word']}'\n"
                f"  - Prefix               : {r['prefix']}\n"
                f"  - Primary Root         : {r['root_word']} (Primitive: '{r['base_primitive']}')\n"
                f"  - Suffix               : {r['suffix']}\n"
                f"  - Word Class (POS)     : {r['word_class']}\n"
                f"  - Derivational Sequence: {r['derivational_sequence']}\n"
                f"  - Semantic Effect      : {r['effect_on_class_meaning']}\n"
                f"  - Normalized Base      : '{r['normalized_base_form']}'\n"
                f"  - Parsed Representation: {r['final_parsed_repr']}\n"
            )

        return report + detailed_section


def main():
    words = ["activate", "activation", "reactivation"]
    parser = DocumentClassificationParserQ4()
    results = parser.parse_words(words)

    print("=========================================================================================")
    print(" Q4: MORPHOLOGICAL PARSING & NORMALIZATION REPORT FOR DOCUMENT CLASSIFICATION ")
    print("=========================================================================================\n")
    print(parser.generate_report(results))


if __name__ == "__main__":
    main()
