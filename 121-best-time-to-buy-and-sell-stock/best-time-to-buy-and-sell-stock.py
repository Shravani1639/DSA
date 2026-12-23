class Solution(object):
    def maxProfit(self, prices):
        result = 0
        minimum = prices[0]
        for i in range(1,len(prices)):
            minimum = min(minimum,prices[i]) #update the minimum 
            result = max(result,prices[i]-minimum ) #update the result
        return result
        