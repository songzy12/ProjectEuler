# https://projecteuler.net/problem=9
#
# b = (N*N-2*N*a) / (2*N-2*a)
# c = N - (a+b)


def pythagorean_triplet(N):
    for a in range(1, N):
        top = N * N - 2 * N * a
        bottom = 2 * N - 2 * a
        if top % bottom != 0:
            continue
        b = top // bottom
        if b <= 0:
            continue
        c = N - a - b
        if c <= 0:
            continue

        return a, b, c
    return 0, 0, 0


if __name__ == "__main__":
    a, b, c = pythagorean_triplet(1000)
    print(a, b, c)
    print(a * b * c)
