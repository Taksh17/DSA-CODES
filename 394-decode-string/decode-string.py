class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        digit=0
        ans=""
        for i in range(len(s)):
            if s[i].isdigit():
                digit=digit*10+int(s[i])
            elif s[i]=="[":
                stack.append((ans,digit))
                ans=""
                digit=0
            elif s[i]=="]":
                prevstr,count=stack.pop()
                ans=prevstr+ans*count
            else:
                ans+=s[i]
        return ans        