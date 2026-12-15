class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            if target <= matrix[i][-1]:
                for n in range(len(matrix[i])):
                    if target == matrix[i][n]:
                        return True
        return False