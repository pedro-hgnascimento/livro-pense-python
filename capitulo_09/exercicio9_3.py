def avoids(palavra: str, letras: list) -> bool:
    n_tem_letra = True
    for letra in letras:
        if(palavra.find(letra) != -1):
            n_tem_letra = False
            break

    return n_tem_letra

# lista = ['a', 'e', 'i', 'o', 'u']

fin = open('capitulo_09/words.txt')

# for line in fin:
#    word = line.strip()
#    if(avoids(word, lista)):
#        print(word)

# Para calcular a combinação de cinco letras que excluam o menor número de palavras
palavras = {}
for line in fin:
    word = line.strip()
    for letra in word:
        if(not(letra in palavras.keys())):
            palavras[letra] = 1
        else:
            palavras[letra] += 1

for k,v in palavras.items():
    print(f"{k}: {v}")

# As letras com menor aparição são [q, j, x, z, w]