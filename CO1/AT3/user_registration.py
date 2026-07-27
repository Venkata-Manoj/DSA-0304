#!/usr/bin/env python3
import re

def validate_email(email):
    """
    Validates Email based on rules:
    - Must start with an alphabet.
    - May contain letters, digits, '.', '_' before '@'.
    - Domain should contain only alphabets.
    - Valid extensions: .com, .org, .edu, .net, .in
    """
    # Regex Breakdown:
    # ^[a-zA-Z]             -> Starts with an alphabet
    # [a-zA-Z0-9._]*       -> Allowed letters, digits, '.', '_' before '@'
    # @[a-zA-Z]+            -> '@' followed by alphabets for the domain
    # \.(com|org|edu|net|in)$ -> Valid extensions at the end
    pattern = r"^[a-zA-Z][a-zA-Z0-9._]*@[a-zA-Z]+\.(com|org|edu|net|in)$"
    return bool(re.match(pattern, email))

def validate_password(password):
    """
    Validates Password based on rules:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character (@, #, $, %, &, !)
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[@#$%&!]", password):
        return False
    return True

def validate_mobile(mobile):
    """
    Validates Mobile Number based on rules:
    - Must contain exactly 10 digits.
    - First digit should be between 6-9.
    """
    pattern = r"^[6-9]\d{9}$"
    return bool(re.match(pattern, mobile))

def main():
    print("=" * 60)
    print("     USER REGISTRATION SYSTEM")
    print("     Credential Validation System using Regex")
    print("=" * 60)

    # Interactive mode or demo run
    choice = input("Do you want to run (1) Interactive Mode or (2) Demo Test Cases? [Default: 2]: ").strip()
    
    if choice == '1':
        email = input("Enter Email Address: ").strip()
        password = input("Enter Password: ").strip()
        mobile = input("Enter Mobile Number: ").strip()

        print("\n--- Validation Results ---")
        print("Valid Email" if validate_email(email) else "Invalid Email")
        print("Strong Password" if validate_password(password) else "Weak Password")
        print("Valid Mobile Number" if validate_mobile(mobile) else "Invalid Mobile Number")
        print("--------------------------")
    else:
        # Predefined Demo Test Cases
        test_cases = [
            {
                "name": "Valid Account 1",
                "email": "john.doe12_@gmail.com",
                "password": "SecurePassword123!",
                "mobile": "9876543210"
            },
            {
                "name": "Invalid Email Start",
                "email": "123john@gmail.com",
                "password": "Password123!",
                "mobile": "8765432109"
            },
            {
                "name": "Invalid Email Domain & Ext",
                "email": "john@g123mail.co",
                "password": "Password123!",
                "mobile": "7654321098"
            },
            {
                "name": "Weak Password (No Special Char)",
                "email": "jane.doe@univ.edu",
                "password": "SecurePassword123",
                "mobile": "6543210987"
            },
            {
                "name": "Invalid Mobile Start & Length",
                "email": "emily@org.org",
                "password": "Strong#Pass99",
                "mobile": "5556543210"
            }
        ]

        for tc in test_cases:
            print(f"\nTest Case: {tc['name']}")
            print(f"  Email:    {tc['email']}")
            print(f"  Password: {tc['password']}")
            print(f"  Mobile:   {tc['mobile']}")
            
            email_res = "Valid Email" if validate_email(tc['email']) else "Invalid Email"
            pass_res = "Strong Password" if validate_password(tc['password']) else "Weak Password"
            mobile_res = "Valid Mobile Number" if validate_mobile(tc['mobile']) else "Invalid Mobile Number"
            
            print(f"  Result:   {email_res} | {pass_res} | {mobile_res}")
            print("-" * 60)

if __name__ == "__main__":
    main()
