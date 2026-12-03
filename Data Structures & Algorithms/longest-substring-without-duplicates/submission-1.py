class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        sett = set() # checking for duplicates

        for r in range(len(s)):

            #invalid window: e.g. abca
            while s[r] in sett:
                sett.remove(s[l])
                l += 1

#window length
            w = (r-l)+1
            longest = max(longest, w)
            sett.add(s[r])

        return longest
