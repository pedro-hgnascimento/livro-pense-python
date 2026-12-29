fin = open('capitulo_09/words.txt')

for line in fin:
    word = line.strip()
    if(len(word) > 20):
        print(word)