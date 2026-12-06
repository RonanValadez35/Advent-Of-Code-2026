def findPathLength(route: str) -> int:
    left = 0
    path = "roygbv"
    right = 0
    while right < len(route):
        if left != 0 and path[left % len(path)] == route[right]:
            right += 1
        left += 1
    return left-1


def sortingFunction(s: str):
    order = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    res = sorted(s, key=lambda x: order.get(x))
    return "".join(res)

with open("input.txt", "r", encoding="utf-8") as f:
  lines = f.read()


print(findPathLength(sortingFunction(lines)))
