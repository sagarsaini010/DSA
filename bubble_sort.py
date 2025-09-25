class Solution:
    def bubble_sort(self,arr):
        n = len(arr)
        count = 0
        for i in range(n):
            swap = 0
            for j in range(n-i-1):
                count+=1
                if arr[j] > arr[j+1]:
                    arr[j],arr[j+1] = arr[j+1],arr[j]
                    swap = 1
            if swap == 0:
                return count
        return count
        
sol = Solution()
arr = [9, 10, 13, 15, 21, 25]

count = sol.bubble_sort(arr)
print(arr,count)
                    