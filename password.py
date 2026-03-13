import re
import math
from pybloom_live import BloomFilter

#Load the common passwords into the Bloom filter

def load_bloom_filter(filename, capacity=15000000, error_rate=0.001):
    bloom = BloomFilter(capacity=capacity, error_rate=error_rate)
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            bloom.add(line.strip())
    return bloom

# Calculate the password entropy

def calculate_entropy(password):
    charset = 0
    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        charset += 32
    if charset == 0:
        return 0
    entropy = len(password) * math.log2(charset)
    return entropy

def password_strength(entropy):
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Reasonable"
    elif entropy < 128:
        return "Strong"
    else:
        return "Very Strong"


# Main password input loop

def main():
    # Load Bloom filter once
    print("Loading common passwords into Bloom filter...")
    bloom = load_bloom_filter("common_pwd.txt")
    print("Bloom filter ready!\n")

    isValid = False

    while not isValid:
        password = input("Enter your password: ")

        # Check Bloom filter for common passwords
        if password in bloom:
            print("This password appears in the common password list. Try another.\n")
            continue

        # Basic rules
        if len(password) < 8:
            print("Password must be at least 8 characters\n")
            continue
        if not re.search(r"[A-Z]", password):
            print("Password must contain an uppercase letter\n")
            continue
        if not re.search(r"[a-z]", password):
            print("Password must contain a lowercase letter\n")
            continue
        if not re.search(r"[0-9]", password):
            print("Password must contain a number\n")
            continue
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            print("Password must contain a special character\n")
            continue

        # Entropy check
        entropy = calculate_entropy(password)
        strength = password_strength(entropy)
        print(f"Entropy: {round(entropy, 2)} | Strength: {strength}")

        if strength in ["Strong", "Very Strong"]:
            print("✅ Password accepted")
            isValid = True
        else:
            print("Password not strong enough. Try again.\n")

# Run program

if __name__ == "__main__":
    main()