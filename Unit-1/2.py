# Text Forensics & Password Policy Auditor

# Accept paragraph
paragraph = input("Enter a multi-word paragraph: ")

# Accept password
password = input("Enter your candidate password: ")

print("\n===== TEXT FORENSICS REPORT =====")

# 1. Word and Sentence Count
words = paragraph.split()
sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\nTotal Words:", len(words))
print("Total Sentences:", sentences)

# 2. Character Breakdown
upper = 0
lower = 0
digits = 0
spaces = 0
special = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")
print("Uppercase Letters:", upper)
print("Lowercase Letters:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 3. Palindrome Words
print("\n===== PALINDROME WORDS =====")

palindrome = []

for word in words:
    clean = word.strip(".,!?;:").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindrome.append(clean)

if palindrome:
    print("Palindrome Words:", palindrome)
else:
    print("No palindrome words found.")

# 4. Reverse Each Word
print("\n===== REVERSED WORDS =====")

for word in words:
    print(word[::-1], end=" ")

print()

# 5. Masked Preview
print("\n===== MASKED PREVIEW =====")

# Mask email-like text
for word in words:
    if "@" in word:
        parts = word.split("@")

        if len(parts) == 2 and len(parts[0]) > 2:
            masked = parts[0][:2] + "*" * (len(parts[0]) - 2) + "@" + parts[1]
            print("Masked Email:", masked)

# Mask phone number (10 digits)
for word in words:
    clean = word.strip(".,!?;:")

    if clean.isdigit() and len(clean) == 10:
        masked = clean[:2] + "*" * 6 + clean[-2:]
        print("Masked Phone:", masked)

# 6. Password Policy Auditor
print("\n===== PASSWORD SECURITY REPORT =====")

score = 0

# Rule 1: Length >= 10
if len(password) >= 10:
    print("1. Minimum Length: Passed")
    score += 1
else:
    print("1. Minimum Length: Failed")

# Rule 2: Mixed Case
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("2. Mixed Case: Passed")
    score += 1
else:
    print("2. Mixed Case: Failed")

# Rule 3: Contains Digit
if any(ch.isdigit() for ch in password):
    print("3. Contains Digit: Passed")
    score += 1
else:
    print("3. Contains Digit: Failed")

# Rule 4: Contains Special Symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("4. Special Symbol: Passed")
    score += 1
else:
    print("4. Special Symbol: Failed")

# Rule 5: No Spaces
if not any(ch.isspace() for ch in password):
    print("5. No Spaces: Passed")
    score += 1
else:
    print("5. No Spaces: Failed")

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strength: Very Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
