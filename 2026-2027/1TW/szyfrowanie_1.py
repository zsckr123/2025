

''' Kod ASCII  https://pl.wikipedia.org/wiki/ASCII'''
''' Zamiana wpisanego znaku na kod ASCII'''
print(f'kod m={ord('m')}')
print(f'kod M={ord('M')}')
lista = ['a','A']
for znak in lista:
    print(f'kod {znak}={ord(str(znak))}')
# # # # 
# # # Szyfrowanie
# # #
# # #
# # #
lista_zaszyfrowana =[]
print('szyfrowanie')
text = input('Podaj tekst do zaszyfrowania=')
for znak in text:
    z = ord(znak)
    lista_zaszyfrowana.append(z)
print(lista_zaszyfrowana)