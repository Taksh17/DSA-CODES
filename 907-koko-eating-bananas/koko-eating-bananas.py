class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        s=1
        e=max(piles)
        ans=0
        while(s<=e):
            m=s+(e-s)//2
            final=0
            for i in range(len(piles)):
                if piles[i]%m!=0:
                    final+=piles[i]//m+1
                else:
                    final+=piles[i]//m
            if(final>h):
                s=m+1
            else:
                ans=m
                e=m-1
        return ans
