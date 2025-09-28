class Solution:
    def right_rotate(self,arr):
        n = len(arr)
        key = arr[-1]
        for i in range(n-2,-1,-1):
            arr[i],arr[i+1] = arr[i+1],arr[i]
        arr[0] = key    
        return arr    
    
    
sol = Solution()

arr = [10,9,15,25,13,21,1]

print(sol.right_rotate(arr))