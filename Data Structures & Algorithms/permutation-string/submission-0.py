class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        l = 0
        for r in range (k-1, len(s2)):
            window = s2[l:r+1]
            if sorted(s1) == sorted(window):
                return True
            l += 1
        return False

            

