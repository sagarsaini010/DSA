class Solution:
    def reverse_array(self,arr,left=0,right=None):
        if right == None:
            right = len(arr)-1
        if left >= right:
            return
        arr[left],arr[right] = arr[right],arr[left]
        self.reverse_array(arr,left+1,right-1)
        

sol = Solution()

arr = [1,2,3,4,5,6,7,8,9,10]

print(sol.reverse_array(arr,3,8))
print(arr)        