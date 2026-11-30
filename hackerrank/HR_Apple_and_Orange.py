def countApplesAndOranges(s, t, a, b, apples, oranges):
    ans_apple = 0
    for apple in apples:
        if s <= a + apple <= t:
            ans_apple += 1
    print(ans_apple)

    ans_orange = 0
    for orange in oranges:
        if s <= b + orange <= t:
            ans_orange += 1
    print(ans_orange)