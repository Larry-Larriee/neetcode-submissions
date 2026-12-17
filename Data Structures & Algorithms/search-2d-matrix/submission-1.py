class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # for row in matrix:
        #     for cell in row:
        #         if cell == target:
        #             return True
        # return False

        for row in matrix:
            if row[-1] < target:
                continue
            else:
                for cell in row:
                    if cell == target:
                        return True
        return False