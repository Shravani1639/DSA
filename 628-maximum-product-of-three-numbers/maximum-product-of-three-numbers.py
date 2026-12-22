class Solution(object):
    def maximumProduct(self, arr):
        n = len(arr)
        maxA = float('-inf')
        maxB = float('-inf')
        maxC = float('-inf')
        minA = float('inf')
        minB = float('inf')

        for i in range(n):
            if arr[i] > maxA:
                maxC = maxB
                maxB = maxA
                maxA = arr[i]
            elif arr[i] > maxB:
                maxC = maxB
                maxB = arr[i]
            elif arr[i] > maxC:
                maxC = arr[i]
            if arr[i] < minA:
                minB = minA
                minA = arr[i]
            elif arr[i] < minB:
                minB = arr[i]

        return max(minA * minB * maxA, maxA * maxB * maxC)        