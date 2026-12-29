def uses_only(palavra: str, letras: list) -> bool:
    usa_letra = True
    aux: str = ''.join(letras)
    for i in palavra:
        if((aux.find(i) == -1)):
            usa_letra = False
            break
    return usa_letra
        

fin = open('capitulo_09/words.txt')
letras = ['a', 'c', 'e', 'f', 'h', 'l', 'o']

for line in fin:
    word = line.strip()
    if(uses_only(word, letras)):
        print(word)