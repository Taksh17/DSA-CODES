class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        maxwater=0
        area=0
        i=0
        j=len(height)-1
        while(i<j):
            width=j-i
            length=min(height[i],height[j])
            area=width*length
            maxwater=max(maxwater,area)
            if(height[i]<height[j]): # agar ham dono ko normally move kra denge to problem hoga kuch iterations miss out hojaenge to usko isse avoid krte hai.
                i+=1
            else:
                j-=1
        return maxwater
        