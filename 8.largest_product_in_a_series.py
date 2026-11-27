# https://projecteuler.net/problem=8


def find_zeros(num):
    zeros = []
    for i in range(len(num)):
        if num[i] == "0":
            zeros.append(i)
    return zeros


def segments_without_zeros(zeros):
    if not zeros:
        return [[0, len(num)]]
    segments = []
    prev_end = 0
    for zero in zeros:
        if zero > prev_end:
            segments.append([prev_end, zero])
        prev_end = zero + 1
    if prev_end < len(num):
        segments.append([prev_end, len(num)])
    return segments


def largest_product_without_zero(num, k):
    if len(num) < k:
        return 0

    cur_prod = 1
    print("\tnum[]:", num[0:k])
    for i in range(k):
        cur_prod *= int(num[i])

    max_prod = cur_prod
    for i in range(0, len(num) - k):
        print("\tnum[]:", num[i + 1 : i + k + 1])
        cur_prod = cur_prod // int(num[i]) * int(num[i + k])
        if cur_prod > max_prod:
            max_prod = cur_prod
    return max_prod


def largest_product(num, k):
    zeros = find_zeros(num)
    segments_without_zero = segments_without_zeros(zeros)

    max_prod = 0
    for start, end in segments_without_zero:
        cur_num = num[start:end]
        print("cur_num:", cur_num)
        partial_prod = largest_product_without_zero(cur_num, k)
        max_prod = max(max_prod, partial_prod)
    return max_prod


if __name__ == "__main__":
    num = "7316717653133062491922511967442657474235534919493496983520312774506326239578318016984801869478851843858615607891129494954595017379583319528532088055111254069874715852386305071569329096329522744304355766896648950445244523161731856403098711121722383113622298934233803081353362766142828064444866452387493035890729629049156044077239071381051585930796086670172427121883998797908792274921901699720888093776657273330010533678812202354218097512545405947522435258490771167055601360483958644670632441572215539753697817977846174064955149290862569321978468622482839722413756570560574902614079729686524145351004748216637048440319989000889524345065854122758866688116427171479924442928230863465674813919123162824586178664583591245665294765456828489128831426076900422421902267105562632111110937054421750694165896040807198403850962455444362981230987879927244284909188845801561660979191338754992005240636899125607176060588611646710940507754100225698315520005593572972571636269561882670428252483600823257530420752963450"
    k = 13
    print(largest_product(num, k))
