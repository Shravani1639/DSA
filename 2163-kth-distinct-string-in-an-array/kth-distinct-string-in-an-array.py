class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen = {}
        for i in arr:
            seen[i] = seen.get(i,0)+1
        for i in arr:
            if seen[i] ==1:
                k = k-1
                if k == 0:
                    return i
        return ""      