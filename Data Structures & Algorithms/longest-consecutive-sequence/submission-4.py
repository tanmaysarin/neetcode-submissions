class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        # Iterate through the SET, not the list
        for num in numSet:
            # 1. Is this the start of a sequence?
            if (num - 1) not in numSet:
                current_length = 1
                
                # 2. If it is the start, how far does the sequence go?
                while (num + current_length) in numSet:
                    current_length += 1
                
                # 3. Update our record
                longest = max(longest, current_length)
                
        return longest