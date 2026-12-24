class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sortedNums = set(nums)
        longest = 0
        for i in sortedNums:
            if i-1 not in sortedNums:
                length = 1
                while i+length in sortedNums:
                    length +=1
                
                longest = max(longest,length)
        
        return longest