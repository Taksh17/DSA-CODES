class Solution(object):
    def calculate(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack = []
        prevop = '+'
        num = 0

        for i in range(len(s)):
            if s[i].isdigit():
                num = num * 10 + int(s[i])

            if s[i] in '+-*/' or i == len(s) - 1:
                if prevop == '+':
                    stack.append(num)

                elif prevop == '-':
                    stack.append(-num)

                elif prevop == '*':
                    stack.append(stack.pop() * num)

                elif prevop == '/':
                    top = stack.pop()
                    stack.append(abs(top) // num * (1 if top >= 0 else -1))

                prevop = s[i]
                num = 0
        return sum(stack)
        