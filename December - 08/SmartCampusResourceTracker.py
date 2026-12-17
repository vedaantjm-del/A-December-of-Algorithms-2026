n = int(input())
reg = list(map(int, input().split()))
reg_cum = []
summ = 0
for i in range(len(reg)):
    summ += reg[i]
    reg_cum.append(summ)
for num in reg_cum:
    print(num, end = " ")
