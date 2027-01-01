class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0,len(nums)-1
        minVal = nums[l]
        while l<=r:
            if nums[l] < nums[r]:
                minVal = min(minVal,nums[l])
            mid = (l+r)//2
            minVal = min(nums[mid],minVal)
            if nums[mid] >= nums[l]:
                l = mid + 1
            else:
                r = mid - 1
        
        return minVal

