class Solution:
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        left = 0
        right = 0
        
        while right <= len(nums) - 1:
            if nums[right] == 0:
                right += 1
            else:
                nums[left],nums[right] = nums[right], nums[left] 
                left += 1
                right += 1

if __name__ == "__main__":
    sol = Solution()
    arr1 = [0,1,0,3,12]
    sol.moveZeroes(arr1)
    print(arr1)
