class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        l = 0
        r = len(nums) - 1
        minNum = 1000

        [3,4,5,6,1,2]
        [1,2]

        [5,0,1,2,3]

        [4,5,6,7,8,9]

        [6,0,1,2,3,4]

        while l <= r:
            m = (l + r) // 2

            minNum = min(minNum, nums[m])

            if nums[l] < nums[r]:
                r = m - 1
            else:
                if nums[l] > nums[m]:
                    r = m - 1
                else:
                    l = m + 1

        return minNum
