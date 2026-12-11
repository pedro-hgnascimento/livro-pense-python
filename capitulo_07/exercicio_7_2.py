# Utilizando o 'eval'

# print(eval('1 + 2 * 3'))

# Ainda sem try/catch
def eval_loop():
    while True:
        entrada = input('Digite uma expressão matemática (ou "sair" para encerrar): ')
        if entrada == "sair":
            break
        print(eval(entrada))

eval_loop()