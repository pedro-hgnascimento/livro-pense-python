# Exercício 7.1: Implementar a função mysqrt(a) que calcula a raiz quadrada de a usando o método de Newton. 
# Em seguida, comparar os resultados com a função sqrt(a) da biblioteca math e imprimir a diferença entre os dois resultados.
from math import sqrt
def mysqrt(a):
    x = a / 2
    while True:
        y = (x + a / x) / 2
        if(y == x):
            break
        x = y
    return x

def test_square_root():
    print(f"{"a":<3}{"mysqrt(a)":<15}{"math.sqrt(a)":<15}{"diff":<12}")
    for a in range(1, 10):
        my_sqrt = mysqrt(a)
        math_sqrt = sqrt(a)
        diff = abs(my_sqrt - math_sqrt)
        print(f"{a:<3}{my_sqrt:<15.10f}{math_sqrt:<15.10f}{diff:<12.10f}")

test_square_root()

