import collections
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = collections.defaultdict(list)

        for word in strs:
            anagram = "".join(sorted(word))
            hashmap[anagram].append(word)
        
        return list(hashmap.values())