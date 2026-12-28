class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        d={}
        for i in range(len(nums)):
            val=target-nums[i]
            if val in d:
                return [i,d[val]]
            else:
                d[nums[i]]=i
        