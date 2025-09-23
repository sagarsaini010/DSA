class Solution:
    def func(self,n):
        if n <= 0:
            return
        self.func(n-1)
        print(n)
    
sol = Solution()

sol.func(4)