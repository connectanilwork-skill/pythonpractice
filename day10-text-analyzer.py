def word_count(text):
    return len(text.split())

def longest_word(text):
    return max(text.split(), key=len)


# Your turn 2: Find shortest word
def shortest_word(text):
    return min(text.split(), key=len)


sentence = input("Type a sentence: ")
words = sorted(set(sentence.lower().split()))
print(f"Letters: {len(sentence)}")
print(f"Words: {word_count(sentence)}")
print(f"Longest: {longest_word(sentence)}")
print(f"Shortest: {shortest_word(sentence)}")

for num, word in enumerate(words, start=1):
    print(f"{num}. {word}")
# Type a sentence: I love momo and I love tea
# Words: 7   Longest: love
# 1. and  2. i  3. love  4. momo  5. tea
