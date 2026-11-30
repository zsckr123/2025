def czy_palindrom_wyraz(x):
    return x==x[::-1]

wyraz = input("napisz dowolny wyraz:")
print(czy_palindrom_wyraz(wyraz))