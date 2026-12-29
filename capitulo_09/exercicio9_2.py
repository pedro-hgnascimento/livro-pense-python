def has_no_e(palavra: str) -> bool:
    if(palavra.find("e") != -1):
        return False
    else:
        return True

fin = open('capitulo_09/words.txt')
total = 0
sem_e = 0
for line in fin:
    total += 1
    word = line.strip()
    if(has_no_e(word)):
        sem_e += 1
        print(word)

print(f"Total de palavras: {total}")
print(f"Total de palavras sem 'e': {sem_e}")
print(f"Percentual de palavras que não tem 'e': {(sem_e / total) * 100:.2f}%")