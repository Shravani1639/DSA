class Solution:
    def maxDistance(self, colors: list[int]) -> int:
        n = len(colors)
        i = 0
        j = n-1
        while colors[0] == colors[j]:
            j = j-1
        while colors[-1] == colors[i]:
            i = i+1
        return max(len(colors)-1-i,j)






        