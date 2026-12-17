class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        average=0
        count=0
        sum=0
        for i in range(k):
            sum+=arr[i]
        average=sum//k
        if(average>=threshold):
            count+=1
        i=0
        j=k
        while(j<len(arr)):
            sum-=arr[i]
            i+=1
            sum+=arr[j]
            j+=1
            average=sum//k
            if average>=threshold:
                count+=1
        return count

        