def symmetric_difference(a, b):
    result = set()

    for item in a:
        if item not in b:
            result.add(item)

    for item in b:
        if item not in a:
            result.add(item)

    return result

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Custom function:", symmetric_difference(A, B))
print("A.symmetric_difference(B):", A.symmetric_difference(B))
print("B.symmetric_difference(A):", B.symmetric_difference(A))
print("A ^ B:", A ^ B)
print("B ^ A:", B ^ A)
