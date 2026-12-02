# 4. Calculate the Sum and Average
n = 10
sum = 0
for i in range(1, n + 1):
    sum = i + sum
print("The number selected:", n)
print("The sum:", sum)
print("The average:", sum / n)

# Eu utilizei o for para percorrer os números de 1 a n e utilizei a operação de soma para calcular a soma.
# Se n for 0, a soma é 0 e a média é indefinida, pois não há números para calcular a média.