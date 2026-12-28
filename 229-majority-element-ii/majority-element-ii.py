class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]]+=1
            else:
                d[nums[i]]=1
        ans=[]
        b=len(nums)//3
        for key,value in d.items():
            if value>b:
                ans.append(key)
        return ans
        