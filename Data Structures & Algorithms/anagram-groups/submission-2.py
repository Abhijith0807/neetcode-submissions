class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strings = defaultdict(list)
        for s in strs:
            alpha_num = [0]*26
            for c in s:
                alpha_num[ord(c)-ord('a')]+=1
            strings[tuple(alpha_num)].append(s)
        return list(strings.values())