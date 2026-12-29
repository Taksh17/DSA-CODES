class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans = []
        curr = []
        def solve(i):
            if i == len(nums):
                ans.append(curr[:])
                return
            curr.append(nums[i])
            solve(i + 1)
            curr.pop()
            solve(i + 1)
        solve(0)
        return ans
        