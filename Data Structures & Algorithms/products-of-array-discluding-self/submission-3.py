class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # The output array does not count toward space complexity
        ans = [1] * len(nums)
        
        # Pass 1: Calculate prefixes and store them directly in 'ans'
        prefix = 1
        for i in range(len(nums)):
            ans[i] = prefix
            prefix *= nums[i]
            
        # Pass 2: Calculate postfixes on the fly and multiply them into 'ans'
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            ans[i] *= postfix
            postfix *= nums[i]
            
        return ans