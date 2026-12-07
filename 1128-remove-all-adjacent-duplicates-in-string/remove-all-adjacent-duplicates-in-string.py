class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        i=0
        while(i<len(s)):
            if len(stack)==0:
                stack.append(s[i])
            else:
                top=stack[-1]
                if(top==s[i]):
                    stack.pop()
                else:
                    stack.append(s[i])
            i+=1
        return "".join(stack)

        