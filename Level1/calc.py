def simpleHash(str):
    hash = 0
    for i in range(len(str)):
        hash = (31 * hash + ord(str[i])) & 0x7FFFFFFF
    return hash

password = input().lower().replace(" ", "")
password2 = input().lower()
password = password * (len(password2) // len(password) + 1)
password1l = password.encode()
password2l = password2.encode()
codel = []
for i in range(len(password2l)):
    codel.append((password1l[i] + password2l[i] - 97 - 97) % 26 + 97)
code = ""
for i in range(len(codel)):
    code += chr(codel[i])
print(simpleHash(password2))
print(code)