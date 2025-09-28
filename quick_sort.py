class Solution:
    def quick_sort(self,arr,st,end):
        if st < end:
            pivot=self.partition(arr,st,end)
            self.quick_sort(arr,st,pivot-1)
            self.quick_sort(arr,pivot+1,end)
            
    def partition(self,arr,st,end):
        idx = st-1
        pivot = arr[end]
        for i in range(st,end):
            if arr[i] <= pivot:
                idx+=1
                arr[i],arr[idx] = arr[idx],arr[i]
        idx+=1
        arr[end],arr[idx] = arr[idx] , arr[end]
        return idx
    
    
sol = Solution()
arr = [9, 10, 13, 15, 21, 25]

count = sol.quick_sort(arr,0,5)
print(arr)
                    