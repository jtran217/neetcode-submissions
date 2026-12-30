class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS,COLS = len(matrix)-1, len(matrix[0])-1

        top,bottom = 0,ROWS

        while top<=bottom:
            m = (top+bottom) // 2

            if target > matrix[m][-1]:
                top = m + 1
            elif target < matrix[m][0]:
                bottom = m - 1
            else:
                break
        
        targetRow = (top + bottom) // 2
        l,r = 0,COLS

        while l<=r:
            m = (l+r)//2
            if matrix[targetRow][m] == target:
                return True
            if target > matrix[targetRow][m]:
                l = m + 1
            else:
                r = m - 1
        
        return False