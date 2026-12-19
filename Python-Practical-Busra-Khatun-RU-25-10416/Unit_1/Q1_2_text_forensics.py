# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor


# Text Forensics & Password Policy Auditor

print("===== TEXT FORENSICS & PASSWORD AUDITOR =====")

# Accept paragraph
paragraph = input("\nEnter a multi-word paragraph: ")

# Accept password
password = input("Enter candidate password: ")


# 1. Word and sentence count
words = paragraph.split()

sentences = paragraph.split(".")

print("\n========== TEXT ANALYSIS ==========")

print("Total Words:", len(words))
print("Total Sentences:", len([s for s in sentences if s.strip()]))

# 2. Character breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:

    if ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

print("\n========== CHARACTER BREAKDOWN ==========")

print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)


# 3. Find palindrome words
palindromes = []

for word in words:

    clean_word = word.strip(".,!?;:").lower()

    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindromes.append(clean_word)

print("\nPalindrome Words:", palindromes)


# 4. Reverse each word
reversed_words = []

for word in words:

    reversed_words.append(word[::-1])

print("Reversed Words:", reversed_words)


# 5. Masked preview
print("\n========== MASKED PREVIEW ==========")

# Mask email if present
if "@" in paragraph:

    email = paragraph.split()

    for word in email:
        if "@" in word:
            clean_email = word.strip(".,!?;:")
            parts = clean_email.split("@")

            if len(parts) == 2:
                username = parts[0]
                domain = parts[1]

                if len(username) > 1:
                    masked = username[0] + "*" * (len(username) - 1)
                else:
                    masked = "*"

                print("Masked Email:",
                      masked + "@" + domain)

# Mask phone number if present
import re

phones = re.findall(r'\b\d{10}\b', paragraph)

for phone in phones:
    print("Masked Phone:", "*" * 6 + phone[-4:])


# 6. Password security audit
print("\n========== PASSWORD SECURITY AUDIT ==========")

rules = [
    (len(password) >= 10, "Minimum 10 characters"),
    (any(ch.isupper() for ch in password) and
     any(ch.islower() for ch in password), "Mixed uppercase and lowercase"),
    (any(ch.isdigit() for ch in password), "Contains a digit"),
    (any(not ch.isalnum() and not ch.isspace()
         for ch in password), "Contains a special symbol"),
    (" " not in password, "No spaces")
]

score = 0

for passed, rule in rules:

    if passed:
        print("[PASS]", rule)
        score += 1

    else:
        print("[FAIL]", rule)


# 7. Password strength
print("\n========== PASSWORD STRENGTH ==========")

print("Security Score:", score, "/ 5")

if score == 5:
    print("Strength: Very Strong")

elif score >= 3:
    print("Strength: Moderate")

else:
    print("Strength: Weak")


print("\n===== AUDIT COMPLETED =====")
