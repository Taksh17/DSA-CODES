class Solution(object):
    def shipWithinDays(self, weights, days):
        """
        :type weights: List[int]
        :type days: int
        :rtype: int
        """
        s=max(weights)
        e=sum(weights)
        ans=0
        while(s<=e):
            m=s+(e-s)//2
            total=0
            dc=1
            for i in range(len(weights)):
                if(weights[i]+total>m):
                    dc+=1
                    total=weights[i]
                else:
                    total+=weights[i]
            if(dc>days):
                s=m+1
            else:
                ans=m
                e=m-1
        return ans

        