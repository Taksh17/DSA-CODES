class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        zc=0
        oc=0
        tc=0
        for i in range(len(nums)):
            if nums[i]==0:
                zc+=1
            elif nums[i]==1:
                oc+=1
            else:
                tc+=1
        i=0
        while zc>0:
            nums[i]=0
            zc-=1
            i+=1
        while oc>0:
            nums[i]=1
            i+=1
            oc-=1
        while tc>0:
            nums[i]=2
            i+=1
            tc-=1
        

        