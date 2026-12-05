class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack=[]
        d={ ')': '(','}': '{', ']': '['}
        for ch in s:
            if ch not in d:
                stack.append(ch)
            else:
                if not stack or stack[-1]!=d[ch]:
                    return False
                stack.pop()
        return len(stack)==0
                


        