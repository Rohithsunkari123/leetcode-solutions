class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]]+=1
            else:
                d[nums[i]]=1
        max_c=0
        ans=0
        for k in d:
            if d[k]>=max_c:
                max_c=d[k]
                ans=k
        return ans