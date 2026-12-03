class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix) #rows
        m = len(matrix[0]) # columns

        l = 0
        r= n*m - 1 #flattened index e.g. if 12 cells, index 11

        while l <= r:
            mid = (l+r) //2 #flattened list mid
            row = mid // m # dividing by columns --> gives us row 
            col = mid % m #remainder of columns --> gives us which column it is it

            
            if matrix[row][col] == target:
                return True

            elif matrix[row][col] < target:
                l = mid + 1
            
            else:
                r = mid - 1

        return False