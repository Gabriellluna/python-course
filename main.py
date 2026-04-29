numero = int(input("Insira um número: "))


def fatorial(n):
    fat = 1
    while n > 0:
        fat = fat * n
        n -= 1
    return fat
print(fatorial(numero))

# def fatorial(num):
#     if num < 2:
#         return 1
#     return num * fatorial(num-1)
#
# print(fatorial(numero))

# 5 * fatorial(num-1) = 5* 4 * 3 * 2 * 1
# para funções recursivas temos que ter o caso base, senão vira loop

def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    lista = list(range(n))
    lista[0] = 0
    lista[1] = 1
    for i in range (2, n):
        menosDois = i-2
        menosUm = i-1
        lista[i] = lista[menosDois] + lista[menosUm]
    return lista[n-1]

print(fibonacci(20))


