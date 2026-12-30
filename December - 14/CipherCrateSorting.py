n = int(input())
words = list(map(str, input().split()))
anagram = []
unique_anagram = {}
maxi = 0
for i in words:
    anagram.append("".join(sorted(i)))
for i in anagram:
    if i not in unique_anagram:
        unique_anagram[i] = 1
    elif i in unique_anagram:
        unique_anagram[i] += 1
    
print(len(unique_anagram), max(unique_anagram.values()))
