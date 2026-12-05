class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # value:index

        for index,num in enumerate(nums):
            want = target - num
            if want in seen:
                return [seen[want],index]
            seen[num] = index
        