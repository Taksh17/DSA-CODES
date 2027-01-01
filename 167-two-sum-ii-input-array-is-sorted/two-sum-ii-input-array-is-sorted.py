class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        s=0
        f=len(numbers)-1
        while(s<f):
            if(numbers[s]+numbers[f]==target):
                return([s+1,f+1])
            elif(numbers[s]+numbers[f]>target):
                f-=1
            else:
                s+=1        