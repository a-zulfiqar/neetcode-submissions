class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        l = 0
        r = len(nums) - 1
        minNum = nums[0]

        while l <= r:
            if nums[l] < nums[r]:
                minNum = min(minNum, nums[l])
                break
            
            m = (l + r) // 2
            minNum = min(minNum, nums[m])

            if nums[l] > nums[m]:
                r = m - 1
            else:
                l = m + 1

        return minNum
