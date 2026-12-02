def czy_palindrom_wyraz(x):
    return x.upper()==x[::-1].upper()

wyraz = input("napisz dowolny wyraz:")
print(czy_palindrom_wyraz(wyraz))