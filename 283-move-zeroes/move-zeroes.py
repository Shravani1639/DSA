class Solution(object):
    def moveZeroes(self,nums):
        n = len(nums)
        count = 0
        for i in range(n):
            if nums[i] != 0:
                nums[count] = nums[i]
                count = count+1
        for i in range(count,n):
            nums[i] = 0
            i = i+1
        return nums

        