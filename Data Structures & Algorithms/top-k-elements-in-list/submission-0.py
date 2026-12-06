class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_frequency_map = {}

        for num in nums:
            num_frequency_map[num] = num_frequency_map.get(num, 0) + 1
        
        num_frequency_map = dict(sorted(num_frequency_map.items(), key=lambda x:x[1], reverse = True))
        result = list(num_frequency_map.keys())[:k]

        return result