def permutations (a):
    if len(a) <= 1:
        return [a]
    res = []
    for i in range(len(a)):
        for p in permutations(a[:i] + a[i+1:]):
            res.append([a[i]] + p)
    return res

print(permutations([1, 2, 3]))
