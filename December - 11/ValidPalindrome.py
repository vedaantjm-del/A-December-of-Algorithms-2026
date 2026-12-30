password = input().strip().lower()
password1 = "".join(i for i in password if i.isalnum())
if password1 == password1[::-1]:
    print("true")
else:
    print("false")
