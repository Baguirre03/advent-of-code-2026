ROYGBV = "roygbv"
mp = {
    "r": 5,
    "o": 0,
    "y": 1,
    "g": 2,
    "b": 3,
    "v": 4
}

with open("input.txt", "r") as file:
    inp = sorted((list(file.read())), key=lambda x: -mp[x])
    res = 0
    cur_spot = 1
    for char in inp:
        while ROYGBV[cur_spot % len(ROYGBV)] != char:
            cur_spot += 1
            res += 1
        cur_spot += 1
    print(res + len(inp))

