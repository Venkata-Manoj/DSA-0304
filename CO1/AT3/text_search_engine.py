#!/usr/bin/env python3
import re

class TextSearchEngine:
    def __init__(self, text):
        self.text = text

    def search_date(self):
        # Matches DD/MM/YYYY, DD-MM-YYYY, or DD.MM.YYYY
        pattern = r"\b\d{2}[/\-.]\d{2}[/\-.]\d{4}\b"
        return re.findall(pattern, self.text)

    def search_phone_number(self):
        # Matches exactly 10-digit numbers
        pattern = r"\b\d{10}\b"
        return re.findall(pattern, self.text)

    def search_hashtag(self):
        # Matches #followed_by_alphanumeric_chars
        pattern = r"#\w+"
        return re.findall(pattern, self.text)

    def search_mention(self):
        # Matches @followed_by_username_chars
        pattern = r"@\w+"
        return re.findall(pattern, self.text)

    def search_prefix(self, prefix):
        # Matches words starting with prefix (case-insensitive)
        escaped_prefix = re.escape(prefix)
        pattern = rf"\b{escaped_prefix}\w*"
        return re.findall(pattern, self.text, re.IGNORECASE)

    def search_suffix(self, suffix):
        # Matches words ending with suffix (case-insensitive)
        escaped_suffix = re.escape(suffix)
        pattern = rf"\w*{escaped_suffix}\b"
        return re.findall(pattern, self.text, re.IGNORECASE)

    def search_word(self, word):
        # Matches exact word (case-insensitive)
        escaped_word = re.escape(word)
        pattern = rf"\b{escaped_word}\b"
        return re.findall(pattern, self.text, re.IGNORECASE)

def main():
    default_text = (
        "Meeting on 12/09/2026\n"
        "Call 9876543210\n"
        "#NLP\n"
        "@OpenAI\n"
        "natural language processing"
    )

    print("=" * 60)
    print("     REGULAR EXPRESSIONS SEARCH ENGINE")
    print("=" * 60)

    print("--- Current Text Document ---")
    print(default_text)
    print("-" * 60)

    choice_text = input("Do you want to use (1) Example text or (2) Enter custom text? [Default: 1]: ").strip()
    if choice_text == '2':
        print("Enter custom text (Press Enter twice to finish):")
        lines = []
        while True:
            line = input()
            if not line and lines and lines[-1] == "":
                break
            if not line:
                lines.append("")
                # Double enter check
                if len(lines) >= 2 and lines[-1] == "" and lines[-2] == "":
                    break
            else:
                lines.append(line)
        text = "\n".join(lines).strip()
    else:
        text = default_text

    engine = TextSearchEngine(text)

    while True:
        print("\nUser Menu:")
        print("1. Search Date")
        print("2. Search Phone Number")
        print("3. Search Hashtag")
        print("4. Search Mention")
        print("5. Search Prefix")
        print("6. Search Suffix")
        print("7. Search Specific Word")
        print("8. Exit")

        choice = input("Enter choice (1-8): ").strip()

        if choice == '1':
            matches = engine.search_date()
            print(f"Dates Found: {matches}")
        elif choice == '2':
            matches = engine.search_phone_number()
            print(f"Phone Numbers Found: {matches}")
        elif choice == '3':
            matches = engine.search_hashtag()
            print(f"Hashtags Found: {matches}")
        elif choice == '4':
            matches = engine.search_mention()
            print(f"Mentions Found: {matches}")
        elif choice == '5':
            prefix = input("Enter prefix to search: ").strip()
            if prefix:
                matches = engine.search_prefix(prefix)
                print(f"Words with prefix '{prefix}': {matches}")
            else:
                print("Prefix cannot be empty.")
        elif choice == '6':
            suffix = input("Enter suffix to search: ").strip()
            if suffix:
                matches = engine.search_suffix(suffix)
                print(f"Words with suffix '{suffix}': {matches}")
            else:
                print("Suffix cannot be empty.")
        elif choice == '7':
            word = input("Enter exact word to search: ").strip()
            if word:
                matches = engine.search_word(word)
                print(f"Occurrences of word '{word}': {matches}")
            else:
                print("Word cannot be empty.")
        elif choice == '8':
            print("Exiting search engine. Goodbye!")
            break
        else:
            print("Invalid choice. Please choose between 1 and 8.")

if __name__ == "__main__":
    main()
