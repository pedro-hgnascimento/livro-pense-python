from math import pi, factorial, pow

# print(1/pi)

def estimate_pi(n: int = 1):
    soma = 0
    for i in range(n):
        soma += (factorial(4 * i) * (1103 + 26390 * i)) / (pow((factorial(i)), 4) * pow(396, 4 * i))

    aux = (2 * pow(2, 0.5)) / (9801)

    inverso_pi = aux * soma

    return 1 / inverso_pi


print(estimate_pi(2))
print(pi)