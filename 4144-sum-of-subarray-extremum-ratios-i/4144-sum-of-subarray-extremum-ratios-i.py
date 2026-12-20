class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        ans=0.0
        for i in range(len(nums)):
            mn=nums[i]
            mx=nums[i]
            for j in range(i,len(nums)):
                mn=min(mn,nums[j])
                mx=max(mx,nums[j])
                ans+=mx/mn
        return ans