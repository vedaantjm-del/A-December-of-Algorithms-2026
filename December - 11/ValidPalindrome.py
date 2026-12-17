password = input().strip().lower()
password1 = ""
for i in password:
    if i.isalnum():
        password1 += i
if password1 == password[::-1]:
    print("true")
else:
    print("false")
