class Solution:
    def mapp(self,arr):
        dic = {}
        for elem in arr:
            dic[elem] = dic.get(elem,0)+1
        print(dic.keys())
        print(dic.values())
        return dic
    
sol = Solution()
arr = [1,1,2,2,3,3,3,5,4,4,5,5,6,7,7,7,6,5,4,7,7,7,7]

print(sol.mapp(arr))