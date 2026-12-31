def uses_all(palavra: str, letras: list) -> bool:
    for letra in letras:
        if(palavra.find(letra) == -1):
            return False
    return True
        


fin = open('capitulo_09/words.txt')
letras = ['a', 'e', 'i', 'o', 'u']
letras2 = ['a', 'e', 'i', 'o', 'u', 'y']

cont = 0
for line in fin:
    word = line.strip()
    if(uses_all(word, letras)):
        cont += 1
        print(word)
    
print(f"Com as letras '{''.join(letras)}' foram encontradas {cont} palavras")

print("\n\n")

fin = open('capitulo_09/words.txt')

cont = 0
for line in fin:
    word = line.strip()
    if(uses_all(word, letras2)):
        cont += 1
        print(word)
    
print(f"Com as letras '{''.join(letras2)}' foram encontradas {cont} palavras")
