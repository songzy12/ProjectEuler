def sum_of_squares_of_odds(n):
    res = 0
    for i in range(1, n + 1, 2):
        res += i * i
    return res


if __name__ == "__main__":
    print(sum_of_squares_of_odds(518000))
