
def fibonnaci(n):
    if n < 1:
        raise ValueError("n must be a positive integer")
    if n == 1 or n == 2:
        return 1
    return fibonnaci(n - 1) + fibonnaci(n - 2)


def gcd(a, b):
    if b == 0:
        return abs(a)
    return gcd(b, a % b)


def compareTo(s1, s2):
    if not s1 and not s2:
        return 0
    if not s1:
        return -1
    if not s2:
        return 1
    if s1[0] < s2[0]:
        return -1
    if s1[0] > s2[0]:
        return 1
    return compareTo(s1[1:], s2[1:])
