class Solution:
    def check_sort(self,arr):
        n = len(arr)
        for i in range(n-1):
            if arr[i] > arr[i+1]:
                return False
        return True
    
sol = Solution()

arr = [1,2,3,4,5,6,7,8]

print(sol.check_sort(arr))