# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor

import re
import string


def mask_sensitive_info(text: str) -> str:
    """Mask email addresses and 10-digit phone numbers in the text."""
    # Mask emails: keep first char and domain
    def mask_email(match):
        email = match.group(0)
        local, domain = email.split("@", 1)
        masked_local = local[0] + "*" * max(len(local) - 1, 2) if local else "***"
        return f"{masked_local}@{domain}"

    text = re.sub(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", mask_email, text)

    # Mask 10-digit phone numbers: keep last 4 digits
    def mask_phone(match):
        digits = match.group(0)
        return "*" * (len(digits) - 4) + digits[-4:]

    text = re.sub(r"\b\d{10}\b", mask_phone, text)
    return text


def analyze_text(paragraph: str) -> dict:
    """Perform forensic text analysis using slicing and string methods."""
    words = paragraph.split()
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for ch in paragraph if ch.isupper())
    lower = sum(1 for ch in paragraph if ch.islower())
    digits = sum(1 for ch in paragraph if ch.isdigit())
    spaces = sum(1 for ch in paragraph if ch.isspace())
    special = sum(1 for ch in paragraph if ch in string.punctuation)

    cleaned_words = [w.strip(string.punctuation) for w in words]
    palindromes = [
        w for w in cleaned_words
        if len(w) > 1 and w.lower() == w.lower()[::-1]
    ]
    reversed_words = [w[::-1] for w in words]

    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "uppercase": upper,
        "lowercase": lower,
        "digits": digits,
        "spaces": spaces,
        "special_symbols": special,
        "palindromes": palindromes,
        "reversed_preview": " ".join(reversed_words),
        "masked_preview": mask_sensitive_info(paragraph),
    }


def audit_password(password: str) -> tuple:
    """Evaluate password against 5 security rules."""
    rules = {
        "Length >= 10 characters": len(password) >= 10,
        "Contains mixed case (upper & lower)": (
            any(c.isupper() for c in password) and any(c.islower() for c in password)
        ),
        "Contains at least one digit": any(c.isdigit() for c in password),
        "Contains at least one special symbol": any(c in string.punctuation for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())
    return score, rules


def main():
    print("=" * 60)
    print("  TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("=" * 60)

    sample_paragraph = (
        "Madam Arora teaches python at level 3! Reach her at "
        "arora.mentor@university.edu or 9876543210. Civic coding is fun."
    )
    paragraph = input("Enter a paragraph (press Enter for sample): ").strip() or sample_paragraph
    password = input("Enter a candidate password (press Enter for sample): ").strip() or "Pyth0n@2026!"

    report = analyze_text(paragraph)
    print("\n--- TEXT FORENSICS REPORT ---")
    print(f"Word Count       : {report['word_count']}")
    print(f"Sentence Count   : {report['sentence_count']}")
    print(f"Uppercase Letters: {report['uppercase']}")
    print(f"Lowercase Letters: {report['lowercase']}")
    print(f"Digits           : {report['digits']}")
    print(f"Spaces           : {report['spaces']}")
    print(f"Special Symbols  : {report['special_symbols']}")
    print(f"Palindrome Words : {report['palindromes']}")
    print(f"Reversed Words   : {report['reversed_preview']}")
    print(f"Masked Preview   : {report['masked_preview']}")

    score, rules = audit_password(password)
    print("\n--- PASSWORD POLICY AUDIT ---")
    for rule, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {rule}")
    print(f"Strength Score   : {score}/5")


if __name__ == "__main__":
    main()
