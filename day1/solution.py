from collections import Counter
import heapq

def findFrequent(nums: list) -> int:
    frequency = Counter(nums)
    res = sorted(frequency.items(), key=lambda x: x[1])
    return int(res[0][0]) * int(res[1][0]) * int(res[2][0])


def heapImplementation(nums: list) -> int:
    frequency = Counter(nums)
    #[freq, number]
    heap = []
    for key, val in frequency.items():
            if len(heap) == 3 and heap[0][0] < -val:
                heapq.heappop(heap)
                heapq.heappush(heap, (-val, key))
            elif len(heap) < 3:
                heapq.heappush(heap, (-val, key))
    answer =  1
    for item in heap:
        answer *= int(item[1])
    return answer
   



with open("input.txt", "r", encoding="utf-8") as f:
  lines = f.read().splitlines()

print("Hashmap + sorting answer: "+ str(findFrequent(lines)))
print("Hashmap + heap: "+ str(heapImplementation(lines)))


