n, y = map(int, input().split())
yen = [10000, 5000, 1000]
ans = [-1, -1, -1]

def recur(d, remain, arr, sum_):
    global ans

    if sum_ > y:
        return

    if d == 2:
        sum_ += yen[d] * remain
        if sum_ == y:
            arr[d] = remain
            ans = arr[:]
        return

    for i in range(remain+1):
        arr[d] = i
        recur(d+1, remain-i, arr, sum_ + yen[d] * i)
        arr[d] = 0


recur(0, n, [0,0,0], 0)

print(" ".join(map(str, ans)))