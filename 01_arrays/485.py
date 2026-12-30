class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        large = 0
        ones = 0
        
        for num in nums:
            if num == 1:
                ones += 1
            else:
                large = max(large, ones)
                ones = 0
        large = max(large, ones)        
                
        return large


if __name__ == "__main__":
    sol = Solution()
    assert  sol.findMaxConsecutiveOnes([1,1,0,1,1,1]) == 3
    assert sol.findMaxConsecutiveOnes([1,0,1,1,0,1]) == 2