class Solution(object):
    def minimumRecolors(self, blocks, k):
        """
        :type blocks: str
        :type k: int
        :rtype: int
        """
        minop=float("inf")
        opcount=0
        for i in range(k):
            if blocks[i]=="W":
                opcount+=1
        minop=min(minop,opcount)
        i=0
        j=k
        while(j<len(blocks)):
            if blocks[i]=="W":
                opcount-=1
            i+=1
            if blocks[j]=="W":
                opcount+=1
            j+=1
            minop=min(minop,opcount)
        return minop

        