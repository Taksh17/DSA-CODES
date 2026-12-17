class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """
        parts=path.split("/")
        stack=[]
        for i in range(len(parts)):
            if(parts[i]=="" or parts[i]=="."):
                continue
            elif(parts[i]==".."):
                if(len(stack)!=0):
                    stack.pop()
            else:
                stack.append(parts[i]) 
        return "/"+"/".join(stack)       