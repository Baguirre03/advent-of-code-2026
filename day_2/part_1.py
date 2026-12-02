ROYGBV = "roygbv"
mp = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

with open("input.txt", "r") as file:
    inp = list(file.read())
    res = 0
    cur_spot = 1
    for char in inp:
        res += mp[char] - cur_spot if mp[char] > cur_spot else mp[char] - cur_spot + len(ROYGBV)
        cur_spot = mp[char]
    print(res)
