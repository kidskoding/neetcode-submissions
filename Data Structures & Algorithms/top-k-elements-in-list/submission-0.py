class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        count = {}

        for x in nums:
            count[x] = count.get(x, 0) + 1

        for x in range(k):
            max_value = max(count.values())
            key = next(k for (k, v) in count.items() if v == max_value)
            res.append(key)
            del count[key]

        return res