class Solution:
    def selection_sort(self,arr):
        n= len(arr)
        for i in range(n):
            temp = i
            for j in range(i,n):
                if arr[temp] > arr[j]:
                    temp = j
            arr[temp],arr[i] = arr[i],arr[temp]
        return arr
    
sol = Solution()

arr = [10,9,15,25,13,21]

print(sol.selection_sort(arr))