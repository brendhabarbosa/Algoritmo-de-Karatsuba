import time
def karatsuba(x, y):
    if x < 10 or y < 10:
        return x * y

    n = max(len(str(x)), len(str(y)))
    m = n // 2

    x_high, x_low = divmod(x,10**m)
    y_high, y_low = divmod(y, 10**m)

    z0 = karatsuba(x_low, y_low)
    z1 = karatsuba(x_low + x_high, y_low + y_high)
    z2 = karatsuba(x_high, y_high)

    return z2 * 10**(2*m) + (z1 - z2 - z0) * 10**m + z0

def com_karatsuba():
    print("Com Karatsuba:")
    print("Números com mesma quantidade de dígitos:")
    print("1234, 5678:",karatsuba(1234, 5678))
    print("11111111, 22222222:",karatsuba(11111111, 22222222))
    print("12345678, 87654321:",karatsuba(12345678, 87654321))

    print("Números com quantidades diferentes:")
    print("123, 456789:", karatsuba(123, 456789))
    print("12345, 678:", karatsuba(12345, 678))
    print("123456, 78901234:", karatsuba(123456, 78901234))

def multiplicacao():
    print("Multiplicação normal:")
    print("Números com mesma quantidade de dígitos:")
    print("1234,5687:", 1234*5678)
    print("11111111,22222222:", 11111111*22222222)
    print("12345678,87654321:", 12345678*87654321)

    print("Números com quantidades diferentes:")
    print("123,456789:", 123*456789)
    print("12345,678:", 12345*678)
    print("123456,78901234:", 123456*78901234)

def num_gigantes():
    a10 = 4829371506
    b10 = 9402837152
    print("Números com 10 dígitos:")

    start = time.time()
    print("Karatsuba:", karatsuba(a10, b10))
    k10 = time.time() - start

    start = time.time()
    print("Multiplicação normal:", a10 * b10)
    n10 = time.time() - start

    print("Tempo Karatsuba:", k10)
    print("Tempo normal:", n10, "\n")

    a50 = 70238491562730495816274839502746193847562039485716
    b50 = 91827364509182736450918273645091827364509182736450
    print("Números com 50 dígitos:")

    start = time.time()
    print("Karatsuba:", karatsuba(a50, b50))
    k50 = time.time() - start

    start = time.time()
    print("Multiplicação normal:", a50 * b50)
    n50 = time.time() - start

    print("Tempo Karatsuba:", k50)
    print("Tempo normal:", n50, "\n")

    a100 = 18273645091827364509182736450918273645091827364509182736450918273645091827364509182736450918273645
    b100 = 56473829104736295810293746574839201827364509182736450918273645091827364509182736450918273645091827
    print("Números com 100 dígitos:")

    start = time.time()
    print("Karatsuba:", karatsuba(a100, b100))
    k100 = time.time() - start

    start = time.time()
    print("Multiplicação normal:", a100 * b100)
    n100 = time.time() - start

    print("Tempo Karatsuba:", k100)
    print("Tempo normal:", n100)

def escolha(q):
    if q == 1:
        com_karatsuba()
    elif q == 2:
        multiplicacao()
    elif q == 3:
        num_gigantes()
    else:
        print("Inválido")
        escolha(int(input()))

print("Escolha se quer exemplos com karatsuba, multiplicação normal ou números gigantes (1-3):")
escolha(int(input()))
