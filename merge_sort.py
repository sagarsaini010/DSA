class Solution():
    def merge_sort(self,arr,left,right):
        if left >= right:
            return
        mid = (left+right)//2
        self.merge_sort(arr,left,mid)
        self.merge_sort(arr,mid+1,right)
        self.merge(arr,left,mid,right)
    
    def merge(self,arr,left,mid,right):
        temp = []
        low = left
        high = mid+1
        while low <= mid and high <= right:
            if arr[low] <= arr[high]:
                temp.append(arr[low])
                low+=1
            elif arr[low] > arr[high]:
                temp.append(arr[high])
                high+=1
        while low <= mid:
            temp.append(arr[low])
            low+=1
        while high <= right:
            temp.append(arr[high])
            high+=1
        
        for i in range(left,right+1):
            arr[i] = temp[i-left]
        
            

sol = Solution()

arr = [10,9,15,25,13,21,1]

sol.merge_sort(arr,0,6)

print(arr)
