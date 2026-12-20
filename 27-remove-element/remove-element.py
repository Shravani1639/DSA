class Solution(object):
    def removeElement(self, nums, val):
        i = 0
        for num in nums:
            if num == val:
                continue 
            else:
                nums[i] = num
                i = i+1
        return i

        