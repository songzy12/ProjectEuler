# https://projecteuler.net/problem=3


def largest_prime_factor(N):
    prime = 1
    while N != 1:
        if prime * prime > N:
            break
        prime += 1
        if N % prime != 0:
            continue
        while N % prime == 0:
            N //= prime
    if N != 1:
        prime = N
    return prime


if __name__ == "__main__":
    print(largest_prime_factor(600851475143))
