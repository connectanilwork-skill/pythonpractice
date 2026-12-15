
# 03_words.py
# Make a file 03_words.py. Ask for two sentences. lower() 
# makes "Momo" and "momo" the same word. split() each 
# sentence into words, then make a set. Print the common 
# words. Your turn: make all_words with |, store both counts 
# in a tuple, unpack it and print both numbers. Bonus: words 
# in only one sentence (^).

# Step 1: Take two sentences
s1 = input("Sentence 1: ").lower()
s2 = input("Sentence 2: ").lower()

# Step 2: Split sentences into words and convert into sets
words1 = set(s1.split())
words2 = set(s2.split())

# Step 3: Find common words
common = words1 & words2
print("Common words:", sorted(common))

# Step 4: Find all unique words
all_words = words1 | words2
print("All words:", sorted(all_words))

# Step 5: Store both word counts in a tuple
counts = (len(words1), len(words2))

# Step 6: Tuple unpacking
count1, count2 = counts

print("Words in Sentence 1:", count1)
print("Words in Sentence 2:", count2)

# Step 7: Bonus - Words in only one sentence
unique_words = words1 ^ words2
print("unique Words in only one sentence:", sorted(unique_words))
