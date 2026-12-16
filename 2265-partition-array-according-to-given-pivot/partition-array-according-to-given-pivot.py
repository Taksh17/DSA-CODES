class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """
        ans=[0]*len(nums)
        cs=0
        cb=0
        ce=0
        for i in range(len(nums)):
            if(nums[i]>pivot):
                cb+=1
            elif(nums[i]<pivot):
                cs+=1
            else:
                ce+=1
        l=0
        for i in range(len(nums)):
            if (nums[i]<pivot):
                ans[l]=nums[i]
                cs-=1
                l+=1
        p=l
        for i in range(len(nums)):
            if(pivot==nums[i]):
                ans[p]=nums[i]
                ce-=1
                p+=1
        q=p
        for i in range(len(nums)):
            if(pivot<nums[i]):
                ans[q]=nums[i]
                cb-=1
                q+=1
        return ans
        