class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        result = []

        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1
        
        buckets = [[] for _ in range(len(nums)+1)]
        
        for num, freq in hashmap.items():
            buckets[freq].append(num)
        
        for bucket in reversed(buckets):
            for num in bucket:
                result.append(num)
                if len(result) == k:
                    return result
        
        return result