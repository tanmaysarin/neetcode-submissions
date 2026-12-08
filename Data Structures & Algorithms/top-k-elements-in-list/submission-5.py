class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        result = []

        # initialize frequency map
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1
        
        # initialize a bucket sort
        buckets = [[] for _ in range(len(nums) + 1)]

        # ad the values in the bucket
        for num, freq in hashmap.items():
            buckets[freq].append(num)
        
        # iterate backwards and find the values
        for bucket in buckets[::-1]:
            for num in bucket:
                result.append(num)
                if len(result) == k:
                    return result