# https://projecteuler.net/problem=14


def compute_collatz_length(n, dp):
    if n in dp:
        return dp[n]
    if n == 1:
        dp[n] = 1
        return 1
    if n % 2 == 0:
        dp[n] = 1 + compute_collatz_length(n // 2, dp)
        return dp[n]
    else:
        dp[n] = 1 + compute_collatz_length(3 * n + 1, dp)
        return dp[n]


def get_max_collatz(maxn):
    max_len = 0
    max_num = 1
    dp = {}
    for cur_num in range(1, maxn + 1):
        cur_len = compute_collatz_length(cur_num, dp)
        if cur_len > max_len:
            max_len = cur_len
            max_num = cur_num
    return max_num


if __name__ == "__main__":
    print(get_max_collatz(1000000))
