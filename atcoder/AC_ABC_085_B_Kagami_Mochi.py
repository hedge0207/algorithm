n = int(input())
mochi = [int(input()) for _ in range(n)]
mochi.sort(reverse=True)
min_ = float("inf")
ans = 0
for diameter in mochi:
    if diameter < min_:
        ans += 1
        min_ = diameter
print(ans)