import random

count = 0

def partition(A, p, r):
    global count
    x, i = A[r], p - 1
    for j in range(p, r):
        count += 1
        if A[j] <= x:
            i += 1
            A[i], A[j] = A[j], A[i]
    A[i + 1], A[r] = A[r], A[i + 1]
    return i + 1

def randomized_partition(A, p, r):
    i = random.randint(p, r)
    A[r], A[i] = A[i], A[r]
    return partition(A, p, r)

def randomized_quicksort(A, p, r):
    if p < r:
        q = randomized_partition(A, p, r)
        randomized_quicksort(A, p, q - 1)
        randomized_quicksort(A, q + 1, r)

A = list(map(int, input("Enter array: ").split()))
randomized_quicksort(A, 0, len(A) - 1)
print("Sorted:", A)
print("Comparisons:", count)
