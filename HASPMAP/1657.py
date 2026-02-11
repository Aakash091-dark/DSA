# 1657. Determine if Two Strings Are Close

from collections import Counter
def close(word1, word2):
    if len(word1) != len(word2):
        return False
    
    freq1 = Counter(word1)
    freq2 = Counter(word2)

    if set(freq1.keys()) != set(freq2.keys()):
        return False
    
    return sorted(freq1.values()) == sorted(freq2.values())

word1 = input()
word2 = input()
print(close(word1,word2))