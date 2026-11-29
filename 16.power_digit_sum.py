# https://projecteuler.net/problem=16


def power_digit_sum(base, exp):
    return sum(int(digit) for digit in str(base**exp))


if __name__ == "__main__":
    print(power_digit_sum(2, 1000))
