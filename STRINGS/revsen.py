str = "one two three four five six seven eight nine ten"
words = str.split(" ")
n = len(words)
for i in range(0, n // 2):
    temp = words[i]
    words[i] = words[n - i -1]
    words[n - i -1] = temp
for i in range(0, n):
    print(words[i], end=" ")