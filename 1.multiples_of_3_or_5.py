# https://projecteuler.net/problem=1


def sum_of_multiples(n, a, b):
    res = 0
    for i in range(1, n):
        if i % a == 0 or i % b == 0:
            res += i
    return res


if __name__ == "__main__":
    print(sum_of_multiples(1000, 3, 5))
