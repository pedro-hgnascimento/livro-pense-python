fin = open('capitulo_09/words.txt')

# print(fin.readline())
# print(fin.readline())

# line = fin.readline()
# word = line.strip()
# print(word)

for line in fin:
    word = line.strip()
    print(word)