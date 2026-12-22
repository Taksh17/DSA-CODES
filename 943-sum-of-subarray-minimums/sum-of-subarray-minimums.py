class Solution(object):
    def sumSubarrayMins(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        pse=[]
        stack1=[]
        for i in range(len(arr)):
            while stack1 and arr[stack1[-1]]>arr[i]:
                stack1.pop()
            if len(stack1)==0:
                pse.append(-1)
            else:
                pse.append(stack1[-1])
            stack1.append(i)
        nse=[]
        stack2=[]
        for i in range(len(arr)-1,-1,-1):
            while stack2 and arr[stack2[-1]]>=arr[i]:
                stack2.pop()
            if not stack2:
                nse.append(len(arr))
            else:
                nse.append(stack2[-1])
            stack2.append(i)
        nse.reverse()
        ans = 0
        for i in range(len(arr)):
            left = i - pse[i]
            right = nse[i] - i

            ans += left * right * arr[i]

        return ans % (10**9 + 7)
        