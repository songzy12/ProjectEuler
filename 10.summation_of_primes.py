# https://projecteuler.net/problem=10


def sum_of_primes_under(n):
    if n < 2:
        return 0
    sieve = [True] * n
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            # starting from i * i since the t * i where t < i has already been
            # marked when examing t.
            for j in range(i * i, n, i):
                sieve[j] = False
    return sum(i for i, is_prime in enumerate(sieve) if is_prime)


if __name__ == "__main__":
    print(sum_of_primes_under(2000000))
