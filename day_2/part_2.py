ROYGBV = "roygbv"
mp = {
    "r": (1, 5),
    "o": (2, 0),
    "y": (3, 1),
    "g": (4, 2),
    "b": (5, 3),
    "v": (6, 4)
}

with open("input.txt", "r") as file:
    inp = sorted((list(file.read())), key=lambda x: -mp[x][1])
    res = 0
    cur_spot = 1
    for char in inp:
        res += mp[char][0] - cur_spot if mp[char][0] > cur_spot else mp[char][0] - cur_spot + len(ROYGBV)
        cur_spot = mp[char][0]
    print(res)

