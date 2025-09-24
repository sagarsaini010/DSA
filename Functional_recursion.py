class Solution:
    def add(self,n):
        if n == 1:
            return 1
        return n+self.add(n-1)
    
sol = Solution()

print(sol.add(10))