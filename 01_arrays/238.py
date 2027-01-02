import numpy

class Solution:
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans = numpy.ones(len(nums), dtype=numpy.int32)
        
        for i in range(len(nums)):
            temp = ans[i]
            ans = ans * nums[i]
            ans[i] = temp
        
        return ans.tolist()