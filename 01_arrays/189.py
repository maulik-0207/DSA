class Solution:
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n= len(nums)
        
        if n == 0:
            return
        if k == 0:
            return
        
        k = k % n
        
        left, right = 0, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        
        left, right = 0, k - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
            
        left, right = k, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
                
if __name__ == "__main__":
    sol = Solution()
    arr1 = [1,2,3,4,5,6,7]
    sol.rotate(arr1, 3)
    print(arr1)
    arr2 = [1]
    sol.rotate(arr2, 100000)
    print(arr2)
    # arr2 = [1]
    # sol.rotate(arr2, 100000)
    # print(arr2)