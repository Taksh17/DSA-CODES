class Solution(object):
    def dailyTemperatures(self, temp):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        stack=[]
        ans=[]
        d={}
        for i in range(len(temp)):
            while stack and temp[stack[-1]]<temp[i]:
                top=stack.pop()
                d[top]=i-top
            stack.append(i)
        while stack:
            top=stack.pop()
            d[top]=0
        for i in range(len(temp)):
            ans.append(d[i])
        return ans

        