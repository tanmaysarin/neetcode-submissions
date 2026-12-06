class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        print(nums)
        for i in range(len(nums)-1):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            else:
                k = len(nums)-1
                j = i+1
                
                while j < k:
                    if nums[i] + nums[j] + nums[k] == 0:
                        ans.append([nums[i], nums[j], nums[k]])
                        j += 1
                        k -= 1
                        
                        while j < k and nums[j] == nums[j-1]:
                            j += 1
                    
                    elif nums[i] + nums[j] + nums[k] > 0:
                        k -= 1
                    elif nums[i] + nums[j] + nums[k] < 0:
                        j += 1
        
        return ans