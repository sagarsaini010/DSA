class Solution:
    def fib_num(self,n):
        if n == 0 or n ==1:
            return n
        return self.fib_num(n-2) + self.fib_num(n-1)
    
sol = Solution()

print(sol.fib_num(10))