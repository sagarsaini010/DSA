class Solution:
    def check_palindrom(self,num):
        n = num
        new_num =0
        while n > 0:
            digit = n%10
            new_num = new_num*10+digit
            n = n//10
        return num == new_num
    
sol = Solution()

print(sol.check_palindrom(1234321))