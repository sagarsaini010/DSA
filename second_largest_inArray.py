class Solution:
    def second_largest(self,arr):
        f_lrg = s_lrg = float('-inf')
         
        for elem in arr:
            if elem > f_lrg:
                s_lrg = f_lrg
                f_lrg=elem     
            elif elem > s_lrg and elem != f_lrg:
                s_lrg = elem
        return s_lrg if s_lrg != float('-inf') else None
    
sol = Solution()

arr = [10,9,15,25,13,21,1]

print(sol.second_largest(arr))