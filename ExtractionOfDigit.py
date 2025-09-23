from math import log10
class Solution:
    def extraction(self,num):
        num_arr = []
        count = 0
        while num >0:
            digit = num%10
            count+=1
            num = num//10
            num_arr.append(digit)
        print(count)
        print(int(log10(1234)+1))
        return num_arr

sol = Solution()
print(sol.extraction(4321)) 