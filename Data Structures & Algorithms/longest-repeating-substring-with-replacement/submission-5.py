class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0
        l = 0
        maxf = 0

        for r in range(len(s)):
            # make hashmap of counts of all alphabets
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]])
            # while the subarray size has more different values than k
            while (r-l+1) - maxf > k:
                # reduce the frequency count of the left most value
                count[s[l]] -= 1
                # and shift the left pointer
                l += 1
            
            res = max(res, r-l+1)
        
        return res