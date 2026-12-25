
# Count vowels
def count_vowels(text):
    count = 0

    for letter in text.lower():
        if letter in "aeiou":
            count += 1

    return count

# Check palindrome
def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

# Count spaces
def count_spaces(text):
    count = 0

    for letter in text:
        if letter == " ":
            count += 1

    return count

# Test functions
print(count_vowels("I love Nepal"))   # 5

print(is_palindrome("Madam"))         # True
print(is_palindrome("Nepal"))         # False

print(count_spaces("I love Nepal"))   # 2
