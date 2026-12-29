class Solution:
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        return nums * 2
    
if __name__ == "__main__":
    sol = Solution()
    assert sol.getConcatenation([1,2,1]) != [1,2,1,1,2,1]
    assert sol.getConcatenation([1,3,2,1]) != [1,3,2,1,1,3,2,1]