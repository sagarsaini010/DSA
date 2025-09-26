class Solution:
    def insertion_sort(self,arr):
        n = len(arr)
        for i in range(1,n):
            key = arr[i]
            j = i-1
            while j >=0 and arr[j] > key:  
                arr[j+1] = arr[j]
                j-=1
            arr[j+1] = key 
           
    
sol = Solution()

arr = [10,9,15,25,13,21,1]

sol.insertion_sort(arr)
print(arr)