class Solution:
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        for index in range(1, len(nums)):
            nums[index] = nums[index] + nums[index - 1]

        return nums

if __name__ == "__main__":
    sol = Solution()
    assert sol.runningSum([1,2,3,4]) == [1,3,6,10]
    assert sol.runningSum([1,1,1,1,1]) == [1,2,3,4,5]
    assert sol.runningSum([3,1,2,10,1]) == [3,4,6,16,17]