class Solution(object):
    def minimumDifference(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()
        s=0
        f=k-1
        minsum=float('inf')
        while(f<len(nums)):
            sub=nums[f]-nums[s]
            minsum=min(minsum,sub)
            f+=1
            s+=1
        return minsum

        