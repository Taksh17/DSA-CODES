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
        sub=0
        ans=float('inf')
        while(f<len(nums)):
            sub=nums[f]-nums[s]
            ans=min(ans,sub)
            s+=1
            f+=1
        return ans

        