def getMoneySpent(keyboards, drives, b):
    ans = -1
    for keyboard in keyboards:
        for drive in drives:
            if keyboard + drive <= b:
                ans = max(ans, keyboard + drive)
    return ans