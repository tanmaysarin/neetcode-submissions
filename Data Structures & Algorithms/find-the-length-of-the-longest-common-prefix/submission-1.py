class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefixes = set()

        for num in arr1:
            s = str(num)
            for end in range(1, len(s)+1):
                prefixes.add(s[:end])
        
        max_len = 0

        for num in arr2:
            s = str(num)
            for end in range(1, len(s)+1):
                if s[:end] in prefixes:
                    max_len = max(max_len, end)
        
        return max_len
