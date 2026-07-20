"""
Exp-1.py: Regular Expressions in Python
Demonstrates regex pattern matching, searching, finding all occurrences, and pattern substitution.
"""

import re

def demonstrate_regex():
    sample_text = """
    Contact us at support@example.com or sales@company.org.
    Phone numbers: +1-555-0199, 123-456-7890, or (555) 000-1234.
    Dates: 2026-07-20, 15/08/2025.
    Price: $199.99 for Item A, $49.50 for Item B.
    """

    print("=== EXP-1: REGULAR EXPRESSIONS DEMONSTRATION ===\n")
    print("Sample Text:", sample_text)

    # 1. Searching for emails
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, sample_text)
    print("1. Extracted Email Addresses:")
    for email in emails:
        print(f"   - {email}")

    # 2. Searching for phone numbers
    phone_pattern = r'\(?\+?\d{1,3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    phones = re.findall(phone_pattern, sample_text)
    print("\n2. Extracted Phone Numbers:")
    for phone in phones:
        print(f"   - {phone}")

    # 3. Matching at start of string (re.match)
    match_result = re.match(r'\s*Contact', sample_text)
    print("\n3. re.match Check (starts with 'Contact'):", bool(match_result))

    # 4. Pattern Substitution (re.sub) - mask emails
    masked_text = re.sub(email_pattern, '[REDACTED EMAIL]', sample_text)
    print("\n4. Masked Emails Result:", masked_text.strip())

    # 5. Word Search with re.search
    search_result = re.search(r'Price:\s*(\$\d+\.\d{2})', sample_text)
    if search_result:
        print(f"\n5. Found First Price: {search_result.group(1)}")

if __name__ == "__main__":
    demonstrate_regex()
