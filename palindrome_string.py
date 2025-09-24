class Solution:
    def check_palindrome(self,string,n=None,revers_str=''):
        if n == None:
            n = len(string)-1
        if n <0:
            return revers_str
        revers_str += string[n]
        return self.check_palindrome(string,n-1,revers_str)
        
        
    
sol= Solution()
string = "momo e"
revers_str = sol.check_palindrome(string)
print(revers_str)
print(revers_str == string)
        # new_str=""
        # for i in range(len(string)-1,-1,-1):
        #     new_str += string[i]
        # return new_str == string