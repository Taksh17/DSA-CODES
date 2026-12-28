class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        d={}
        for i in range(len(strs)):
            v="".join(sorted(strs[i]))
            if v in d:
                d[v].append(strs[i])                
            else:
                d[v]=[strs[i]]
        return list(d.values())
        