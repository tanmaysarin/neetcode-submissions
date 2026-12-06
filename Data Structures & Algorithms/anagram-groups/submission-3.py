import collections
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]
        
        hashmap = collections.defaultdict(list)

        for word in strs:
            wordAnagram = "".join(sorted(word))
            hashmap[wordAnagram].append(word)

        return list(hashmap.values())