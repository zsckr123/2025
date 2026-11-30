def czy_palindrom(tekst):    
    return tekst == tekst[::-1]

print(czy_palindrom("ala"))   # True
print(czy_palindrom("kajak"))               # False