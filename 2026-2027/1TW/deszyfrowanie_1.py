# print(chr(97))

lista = [122, 98, 108, 105, 122, 97, 106, 97, 32, 115, 105, 101, 32, 115, 119, 105, 101, 116, 97]
tmp = ''
for znak in lista:
    tmp += chr(znak) # tmp = tmp + chr(znak)
print(tmp)