class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dict = {}
        res = 0
        l = 0

        for r in range(len(s)):
            dict[s[r]] = 1 + dict.get(s[r],0)
            #if invalid and the least frquence char is greater then k
            while (r-l+1) - max(dict.values()) > k:
                #decrement the character count at which the left pointer is pointing at in order to increment to the left 
                dict[s[l]] -= 1 
                #increment the left
                l  += 1
            #each time get max len of the result
            res = max (res, r -l + 1 )
        return res 
        #O(26 n)