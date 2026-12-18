text = input("Enter paragraph: ")
password = input("Enter password: ")

words = text.split()

print("Words:", len(words))
print("Sentences:", text.count('.') + text.count('!') + text.count('?'))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Spaces:", text.count(' '))
print("Special characters:", sum(not c.isalnum() and c != ' ' for c in text))

print("Palindrome words:", [w for w in words if w.lower() == w[::-1].lower()])
print("Reversed words:", [w[::-1] for w in words])
print("Masked preview:", text[:3] + "*" * max(0, len(text)-3))

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and c != ' ' for c in password),
    ' ' not in password
]

print("Password score:", sum(rules), "/5")
print("Strong password" if all(rules) else "Weak password")