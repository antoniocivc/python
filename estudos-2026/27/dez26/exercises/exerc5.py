# 5. Calculate a Factorial

n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
    print(f"Factorial of {i} is {factorial}")
print(factorial)

# Eu utilizei o for para percorrer os números de 1 a n e utilizei a operação de multiplicação para calcular o fatorial. 
# A cada iteração, eu multiplico o valor atual do fatorial pelo número atual do loop e imprimo o resultado. No final, eu imprimo o fatorial final.
# Se n for 0, o fatorial é 1, pois 0! = 1.