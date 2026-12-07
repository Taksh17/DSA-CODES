class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        ans=0
        for i in range(len(sentences)):
            v=len(sentences[i].split())
            if(v>ans):
                ans=v
        return ans
        