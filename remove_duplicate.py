class Solution:
    def remove_duplicate(self,arr):
        j= 0
        n = len(arr)
        for i in range(n):
            if arr[i] > arr[j]:
                j+=1
                arr[i],arr[j] = arr[j] , arr[i]
        return arr


sol = Solution()

arr = [1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,4,5,6,7,8]

print(sol.remove_duplicate(arr))