class Solution(object):
    def validateStackSequences(self, pushed, popped):
        """
        :type pushed: List[int]
        :type popped: List[int]
        :rtype: bool
        """
        stack=[]
        i=0
        for j in range(len(pushed)):
            stack.append(pushed[j])
            while stack and stack[-1]==popped[i]:
                stack.pop()
                i+=1
        return len(stack)==0
        