class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        totalLen = len(nums1) + len(nums2)
        halfLen = totalLen // 2

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        l, r = 0, len(nums1) - 1


        [1,5,7]
        [2,3,4,5,6]
        while True:
            mN1 = (l + r) // 2
            mN2 = halfLen - mN1 - 2 # EXPLAIN THIS

            lMidN1 = nums1[mN1] if mN1 >= 0 else float("-infinity")
            rMidN1 = nums1[mN1 + 1] if (mN1 + 1) < len(nums1) else float("infinity")
            lMidN2 = nums2[mN2] if mN2 >= 0 else float("-infinity")
            rMidN2 = nums2[mN2 + 1] if (mN2 + 1) < len(nums2) else float("infinity")

            if lMidN1 <= rMidN2 and lMidN2 <= rMidN1:
                if totalLen % 2:
                    return min(rMidN1, rMidN2)

                return (max(lMidN1, lMidN2) + min(rMidN1, rMidN2)) / 2
            elif lMidN1 > rMidN2:
                r = mN1 - 1
            else:
                l = mN1 + 1



        

        

            