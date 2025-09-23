class Solution:
    def armstrong(self,num):
        n = num
        p = len(str(num))
        new_num= 0
        while n > 0:
            ex_num = n%10
            new_num = new_num + ex_num**p
            n = n//10
        return new_num == num
    
sol = Solution()

print(sol.armstrong(16341))