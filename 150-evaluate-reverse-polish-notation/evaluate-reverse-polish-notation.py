class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack=[]
        for i in range(len(tokens)):
            if(tokens[i] not in ["+","-","*","/"]):
                stack.append(int(tokens[i]))
            else:
                if(tokens[i]=="+"):
                    a=stack.pop()
                    b=stack.pop()
                    total=b+a
                    stack.append(total)
                elif(tokens[i]=="-"):
                    a=stack.pop()
                    b=stack.pop()
                    total=b-a
                    stack.append(total)
                elif(tokens[i]=="*"):
                    a=stack.pop()
                    b=stack.pop()
                    total=b*a
                    stack.append(total)
                else:
                    a=stack.pop()
                    b=stack.pop()
                    fun=b*a
                    if fun<0:
                        total=int(abs(b)/abs(a))*-1
                    else:
                        total=int(b/a)
                    stack.append(total)
        return stack[0]
                
        