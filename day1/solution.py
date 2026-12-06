from collections import Counter
def findFrequent(nums: list) -> int:
    frequency = Counter(nums)
    res = sorted(frequency.items(), key=lambda x: x[1])
    print(res)
    return int(res[0][0]) * int(res[1][0]) * int(res[2][0])

with open("input.txt", "r", encoding="utf-8") as f:
  lines = f.read().splitlines()

print(findFrequent(lines))

