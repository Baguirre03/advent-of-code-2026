ROYGBV = "roygbv"
with open("input.txt", "r") as file:
    inp = list(file.read())
    res = 0
    cur_spot = 1
    for char in inp:
        while ROYGBV[cur_spot % len(ROYGBV)] != char:
            cur_spot += 1
            res += 1
        cur_spot += 1
    print(res + len(inp))
