class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = n * [0]
        suff = n * [0]
        res = n * [0]

        pre[0] = suff[n-1] = 1

        for i in range(1,n):
            pre[i] = pre[i-1] * nums[i-1]
        
        for i in range(n-2,-1,-1):
            suff[i] = suff[i+1] * nums[i+1]
        
        for i in range(n):
            res[i] = suff[i] * pre[i]
        return res