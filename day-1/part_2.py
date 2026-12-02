from collections import Counter

input = []
with open("input.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        input.append(int(line.replace("\n", "")))

def solve(inp):
    res = []
    tmp = sorted(Counter(inp).items(), key=lambda x: -x[1])
    return tmp[-1][0] * tmp[-2][0] * tmp[-3][0]

print(solve(input))