class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tDict = {}
        sDict = {}
        for i in s:
            sDict[i] = sDict.get(i, 0) + 1
        for i in t:
            tDict[i] = tDict.get(i, 0) + 1
        return tDict == sDict