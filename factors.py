from math import *
class Solution:
    def factors(self,num):
        for i in range(1,int(sqrt(num))+1):
            if num % i == 0:
                print(i)
                if num//i != i:
                    print(num//i)
                    
                    
sol = Solution()

sol.factors(20)
                