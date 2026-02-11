from collections import Counter

count = Counter()
while True:
    line = input()
    if line == "":
        break
    for ch in line:
        if 'a' <= ch <= 'z':
            count[ch] += 1

max_char, max_c = max(count.items(), key=lambda x: x[1])
print(f"{max_char} : {max_c}")