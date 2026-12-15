class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        nums.reverse()
        k=k%len(nums)
        i=0
        j=k-1
        while(i<j):
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
            j-=1
        p=k
        q=len(nums)-1
        while(p<q):
            nums[p],nums[q]=nums[q],nums[p]
            p+=1
            q-=1

        