# 2. Count Even and Odd Numbers
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)
even = 0
odd = 0

for n in numbers:
    if n % 2 == 0:
        even += 1        
    else:
        odd += 1
        
print("Number of even numbers:", even)
print("Number of odd numbers:", odd)

# Eu utilizei o for para percorrer a tupla de números e utilizei a condição if para verificar se o número é par ou ímpar.
# Para cada condição atendida, eu somava 1 no contador respectivo.