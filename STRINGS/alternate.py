def alternate(word1, word2):

    m = []
    i,j = 0,0
    len1, len2 = len(word1), len(word2)

    while i < len1 and j < len2:
        m.append(word1[i])
        m.append(word2[j])
        i += 1
        j += 1
    
    while i < len1:
        m.append(word1[i])
        i += 1
    
    while j < len2:
        m.append(word2[j])
    
    return ''.join(m)

word1 = input("Enter the first word: ")
word2 = input("Enter the seconf word: ")
a = alternate(word1, word2)
print(a)

from itertools import zip_longest

'''class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        return ''.join(a + b for a, b in zip_longest(word1, word2, fillvalue=''))'''
