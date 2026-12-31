def consecutivas(palavra:str) -> bool:
    for i in range(len(palavra) - 5):
        if(palavra[i] == palavra[i+1] and palavra[i+2]==palavra[i+3] and palavra[i+4]==palavra[i+5]):
            return True
    return False

fin = open('capitulo_09/words.txt')

cont = 0
for line in fin:
    word = line.strip()
    if(consecutivas(word)):
        cont += 1
        print(word)

print(f"Total de palavras encontradas: {cont}")
