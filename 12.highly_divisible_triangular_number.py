# https://projecteuler.net/problem=12


def count_divisors(n):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            count += 2 if i * i != n else 1
    return count


def get_highly_divisible_triangular_number(min_divisor_count):
    n = 1
    while True:
        triangle = n * (n + 1) // 2
        count = count_divisors(triangle)
        if count > min_divisor_count:
            return triangle

        n += 1


if __name__ == "__main__":
    print(get_highly_divisible_triangular_number(500))
