n = int(input()) 
arr1 = list(map(str, input().split())) 
lenarr = sorted([len(n) for n in arr1]) 
newarr = sorted(arr1, key = len)
for word in newarr: 
  print(word, end = " ")
