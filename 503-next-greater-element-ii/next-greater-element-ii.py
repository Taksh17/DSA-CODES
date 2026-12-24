class Solution(object):
    def nextGreaterElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans=[-1]*len(nums)
        stack=[]
        n=len(nums)
        for i in range(2*n):
            curr=i%n
            while stack and nums[stack[-1]]<nums[curr]:
                top=stack.pop()
                ans[top]=nums[curr]
            if i<n:
                stack.append(i)
        return ans