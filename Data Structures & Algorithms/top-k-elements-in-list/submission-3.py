class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        # creating a frequency map
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1
        
        # creating list buckets
        freq = [[] for _ in range(len(nums)+1)]

        # populating buckets
        for num, count  in hashmap.items():
            freq[count].append(num)
        
        ans = []

        # retriving top k
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans
