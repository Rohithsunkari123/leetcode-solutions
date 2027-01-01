class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        l=0
        r=k-1
        w_sum=0
        w_avg=0
        w_sum=sum(nums[l:r+1])
        max_avg=w_sum/k
        while r < len(nums)-1:
            w_sum=w_sum-nums[l]+nums[r+1]
            w_avg=w_sum/k
            max_avg=max(w_avg,max_avg)
            l+=1
            r+=1
        return max_avg
            