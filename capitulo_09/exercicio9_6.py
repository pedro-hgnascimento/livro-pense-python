def is_abecedarian(palavra:str) -> bool:
    codigo = ord(palavra[0])
    for letra in palavra:
        if(ord(letra) < codigo):
            return False
        codigo = ord(letra)
    return True
    

fin = open('capitulo_09/words.txt')

cont = 0
for line in fin:
    word = line.strip()
    if(is_abecedarian(word)):
        print(word)
        cont +=1

print(f"Foram encontradas {cont} palavras em ordem alfabética.")