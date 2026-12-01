def failure(P):
    f, i, j = [0] * len(P), 1, 0
    while i < len(P):
        if P[j] == P[i]:
            f[i] = j + 1
            i += 1
            j += 1
        elif j > 0:
            j = f[j - 1]
        else:
            i += 1
    return f

def kmp(T, P):
    f, i, j = failure(P), 0, 0
    while i < len(T):
        if P[j] == T[i]:
            if j == len(P) - 1:
                return i - len(P) + 1
            i += 1
            j += 1
        elif j > 0:
            j = f[j - 1]
        else:
            i += 1
    return -1

T = input("Text: ")
P = input("Pattern: ")
print("Failure function:", failure(P))
k = kmp(T, P)
print("Pattern found at index", k) if k >= 0 else print("No match")
