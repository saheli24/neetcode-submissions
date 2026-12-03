class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dict = {}
        t_dict = dict()

        for i in s:
           s_dict[i] = s_dict.get(i,0) + 1
        
        for j in t:
           t_dict[j] = t_dict.get(j,0) + 1
        
        for k in s_dict: 
            #e.g. if s= anagramz and t= ranagram (no z, assign the value to 0 in the t_dict)
            if s_dict[k] != t_dict.get(k, 0):
                return False

        return True

