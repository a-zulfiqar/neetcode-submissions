class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if len(nums) < k:
            return []

        # [9, 5, 2, 7, 8, 9, 4, 1, 3]
        # [1, 1, 1, 1, 1, 1, 10]
        # [1/, 3/, 1/, 2/, 0/, 5]

        outputList = []
        queue = collections.deque()
        l = r = 0

        while r < len(nums):
            while queue and nums[queue[-1]] < nums[r]:
                queue.pop()

            queue.append(r)

            if r >= k - 1:
                outputList.append(nums[queue[0]])
                l += 1

            if l > queue[0]:
                queue.popleft()

            r += 1

        return outputList

            


