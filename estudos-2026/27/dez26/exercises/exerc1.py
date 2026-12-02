# 1. Find Numbers Divisible by 7 and 5
for num in range(1500, 2701):
    if num % 7 == 0 and num % 5 == 0:
        print(num)
# Utilizei o range para percorrer os números de 1500 a 2700 e utilizei a condição if para verificar se o número é divisível por 7 e 5. 
# Se for, ele será impresso na tela.