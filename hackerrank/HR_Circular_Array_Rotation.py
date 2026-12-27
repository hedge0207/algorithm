def circularArrayRotation(a, k, queries):
    n = len(a)
    ans = []
    for query in queries:
        ans.append(a[(query - k) % n])
    return ans