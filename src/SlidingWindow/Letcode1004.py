class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        lng=0
        left=0
        for right,num in enumerate(nums):
            if num==0 :
                k-=1
            while k<0:
                if nums[left] ==0:
                    k+=1
                left+=1
            lng=max(lng,right-left+1)
        return lng