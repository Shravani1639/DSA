class Solution(object):
    def maximumDifference(self, nums):
        minimum = nums[0]
        max_diff = -1
        for i in range(1,len(nums)):
            if nums[i] > minimum:
                max_diff = max(max_diff,nums[i]-minimum)
            else:
                minimum = nums[i]
        return max_diff
        