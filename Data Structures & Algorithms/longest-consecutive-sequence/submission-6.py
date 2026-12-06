class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        longest = 0

        for num in hashSet:
            if num-1 not in hashSet:
                # new occurance
                count = 1

                while num+count in hashSet:
                    count +=1
                
                longest = max(longest, count)
        
        return longest