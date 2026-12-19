class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        copy=nums[:]
        while(k):
            k-=1
            for i in range(len(nums)):
                if(i>0 and nums[i]>nums[i-1]):
                    print("First")
                    copy[i]+=1
                if(i<len(nums)-1 and nums[i]<=nums[i+1]):
                    copy[i]-=1
                    print("Second")
            nums=copy[:]
        return nums