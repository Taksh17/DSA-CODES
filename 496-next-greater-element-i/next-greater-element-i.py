class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        stack=[]
        d={}
        ans=[]
        for i in range(len(nums2)):
            while stack and stack[-1]<nums2[i]:
                top1=stack.pop()
                d[top1]=nums2[i]
            stack.append(nums2[i])
        while stack:
            top=stack.pop()
            d[top]=-1
        for i in range(len(nums1)):
            ans.append(d[nums1[i]])
        return ans

        