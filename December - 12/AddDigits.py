num = int(input())

while num >= 10:
    digit_sum = 0
    temp_num = num

    while temp_num > 0:
        digit = temp_num % 10
        digit_sum += digit
        temp_num //= 10

    num = digit_sum

print(num)
