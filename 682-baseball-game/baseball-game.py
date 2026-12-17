class Solution(object):
    def calPoints(self, op):
        """
        :type operations: List[str]
        :rtype: int
        """
        stack=[]
        for i in range(len(op)):
            if op[i] not in ("C","D","+"):
                stack.append(int(op[i]))
            else:
                if(op[i]=="C"):
                    stack.pop()
                elif(op[i]=="D"):
                    top=stack[-1]
                    val=top*2
                    stack.append(val)
                else:
                    top1=stack[-1]
                    top2=stack[-2]
                    val=top1+top2
                    stack.append(val)
        return sum(stack)       