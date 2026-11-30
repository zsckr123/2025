def czy_palindrom(tekst):
    oczyszczony = tekst.lower().replace(" ", "")
    return oczyszczony == oczyszczony[::-1]


print(czy_palindrom("Kobyła ma mały bok"))   # True
print(czy_palindrom("kajak"))               # False