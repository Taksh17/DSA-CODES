class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        nums.reverse()
        k=k%len(nums)
        l=0
        m=k-1
        while(l<m):
            nums[l],nums[m]=nums[m],nums[l]
            l+=1
            m-=1     
        p=k
        q=len(nums)-1
        while(p<q):
            nums[p],nums[q]=nums[q],nums[p]
            p+=1
            q-=1
