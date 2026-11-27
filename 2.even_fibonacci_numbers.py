# https://projecteuler.net/problem=2


def sum_of_even_fibonacci(n):
    a, b = 1, 2
    res = 0
    while a <= n:
        if a % 2 == 0:
            res += a
        a, b = b, a + b
    return res


if __name__ == "__main__":
    print(sum_of_even_fibonacci(4000000))
