class Solution:
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        left = 0
        right = len(matrix[0]) - 1
        top = 0
        bottom = len(matrix) - 1
        result = []
        
        while top <= bottom and left <= right:
            
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1
            
            for j in range(top, bottom + 1):
                result.append(matrix[j][right])
            right -= 1
            
            if not (left <= right and top <= bottom):
                break
            
            for k in range(right, left - 1, -1):
                result.append(matrix[bottom][k])
            bottom -= 1
                
            for l in range(bottom, top -1, -1):
                result.append(matrix[l][left])
            left += 1
            
        return result
    
if __name__ == "__main__":
    sol = Solution()
    # print(sol.spiralOrder([[1,2,3],[4,5,6],[7,8,9]]))
    print(sol.spiralOrder([[1,2,3,4],[5,6,7,8],[9,10,11,12]]))
