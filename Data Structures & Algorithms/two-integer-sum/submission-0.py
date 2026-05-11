class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
    
        for (i, x) in enumerate(nums):
            if x in dict.keys():
                return [dict[x], i]
            else:
                complement = target - x
                dict[complement] = i
                
        return []