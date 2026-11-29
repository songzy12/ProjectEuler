# https://projecteuler.net/problem=15
#
# This is \binom{N+M}{N}

from math import comb


def lattice_paths(n, m):

    return comb(n + m, n)


if __name__ == "__main__":
    print(lattice_paths(20, 20))
