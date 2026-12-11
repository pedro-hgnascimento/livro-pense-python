
# 65 a 90  [A-Z]
# 97 a 122 [a - z]
 
# for i in range(65, 130):
#     print(f"{i} - {chr(i)}")

def rotate_word(palavra: str, n: int) -> str:
    aux = ''
    for c in palavra:
        codigo = ord(c)    # aqui tenho o código do caractere
        for i in range(abs(n)):
            if(n > 0):
                codigo += 1
            elif(n < 0):
                codigo -= 1

            if(codigo == 64):
                codigo = 122
            if(codigo == 91):
                codigo = 97
            if(codigo == 96):
                codigo = 90
            if(codigo == 123):
                codigo = 65

        aux += chr(codigo)
    return aux

    
        

p1 = 'IBM'
p2 = 'cheer'
p3 = 'melon'

print(f"{p2} => {rotate_word(p2, 7)}")
print(f"{p3} => {rotate_word(p3, -10)}")
print(f"{p1} => {rotate_word(p1, -1)}")
