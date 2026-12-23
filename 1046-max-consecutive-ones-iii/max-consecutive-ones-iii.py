class Solution(object):
    def longestOnes(self, nums, k):
        n = len(nums)
        result = 0
        l = 0
        for i in range(n):
            if nums[i] == 0:
                if k == 0:
                    while nums[l] != 0 : l=l+1
                    l=l+1
                else:
                    k = k-1
            result = max(result,i-l+1)
        return result

        