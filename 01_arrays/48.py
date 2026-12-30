class Solution:
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        length = len(matrix)
        for i in range(length - 1):
            for j in range(i + 1, length):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        
        for i in range(length):
            left = 0
            right = length - 1
            while left < right:
                matrix[i][left], matrix[i][right] = matrix[i][right], matrix[i][left]
                left += 1
                right -= 1
        
if __name__ == "__main__":
    sol = Solution()
    arr1 = [[1,2,3],[4,5,6],[7,8,9]]
    sol.rotate(arr1)
    assert arr1 == [[7,4,1],[8,5,2],[9,6,3]]
    arr2 = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
    sol.rotate(arr2)
    assert arr2 == [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]] 