class Solution(object):
    def removeKdigits(self, num, k):
        """
        :type num: str
        :type k: int
        :rtype: str
        """
        stack=[]
        ans=0
        for i in range(len(num)):
            while stack and k>0 and stack[-1]>num[i]:
                stack.pop()
                k-=1
            stack.append(num[i])
        while k>0:
            stack.pop()
            k-=1
        ans=''.join(stack).lstrip('0')
        return ans if ans else "0"
        