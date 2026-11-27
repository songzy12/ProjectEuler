# https://projecteuler.net/problem=7

from math import sqrt


def is_prime(t, primes):
    for i in primes:
        if i > sqrt(t):
            return True
        if t % i == 0:
            return False
    return True


def nth_prime(n):
    primes = [2]
    while len(primes) < n:
        t = primes[-1] + 1
        while not is_prime(t, primes):
            t += 1
        primes.append(t)

    return primes[n - 1]


if __name__ == "__main__":
    n = 10001
    print(nth_prime(n))
