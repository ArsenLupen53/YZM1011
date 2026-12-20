"""
Task 8 – Word Frequency:
Given a sentence, ignore case and the characters . , ! ? and return a dictionary that maps each word to
how many times it occurs. Then write most_common(counts), which returns the most frequent word. If there
is a tie, return the word that comes first alphabetically.

Expected output:
{'python': 2, 'is': 2, 'fun': 1, 'and': 1, 'easy': 1}
Most common: is
"""

def word_counts(sentence):
    # TODO: write your solution here
    sentence = sentence.lower()
    for ch in ".,!?":
        sentence = sentence.replace(ch, "")
    counts={}
    for word in sentence.split():
        if word in counts:
            counts[word]+=1
        else:
            counts[word]=1
    return counts
    


def most_common(counts):
    # TODO: write your solution here
    maks = max(counts.values())
    for key in sorted(counts):
        if maks == counts[key]:
            return key


counts = word_counts("Python is fun, and Python is easy!")
print(counts)
print("Most common:", most_common(counts))
