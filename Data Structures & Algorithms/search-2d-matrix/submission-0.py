class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if len(matrix) == 0 or len(matrix[0]) == 0:
            return False
                
        lB = 0
        rB = len(matrix) - 1
        l = 0
        r = len(matrix[0]) - 1

        while lB <= rB:
            mB = (rB + lB) // 2

            if target < matrix[mB][l]:
                rB = mB - 1
                continue
            elif target > matrix[mB][r]:
                lB = mB + 1
                continue
            else:
                print("break")
                break

        if rB < lB:
            return False

        while l <= r:
            m = (r + l) // 2

            if target < matrix[mB][m]:
                r = m - 1
            elif target > matrix[mB][m]:
                l = m + 1
            else:
                return True

        return False


