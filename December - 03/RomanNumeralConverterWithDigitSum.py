roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
roman_input = input().strip()
number = 0
for i in range(len(roman_input)):
    if i < len(roman_input) - 1 and roman[roman_input[i]] < roman[roman_input[i+1]]:
        number -= roman[roman_input[i]]
    else:
        number += roman[roman_input[i]]
total = 0
for i in str(number):
    total += int(i)
print(number, total)
