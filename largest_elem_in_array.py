class Solution:
    def largest(self,arr):
        big = float('-inf')
        for elem in arr:
            if elem > big:
                big = elem
        return big
    
sol = Solution()

arr = [10,9,15,25,13,21,1]

print(sol.largest(arr))