# 3. FizzBuzz
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)    

# Eu utilizei o for para percorrer os números de 1 a 50 e utilizei a condição if para verificar se o número é múltiplo de 3, 5 ou ambos.
# Se o número for múltiplo de 3 e 5, eu imprimo "FizzBuzz". Se for múltiplo apenas de 3, eu imprimo "Fizz". Se for múltiplo apenas de 5, eu imprimo "Buzz". Caso contrário, eu imprimo o próprio número.