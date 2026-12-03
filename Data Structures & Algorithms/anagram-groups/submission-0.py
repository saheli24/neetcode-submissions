class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for i in strs:
            if tuple(sorted(i)) in dict.keys():
                dict[tuple(sorted(i))].append(i)
            else:
                dict[tuple(sorted(i))] = [i]
        return list(dict.values())