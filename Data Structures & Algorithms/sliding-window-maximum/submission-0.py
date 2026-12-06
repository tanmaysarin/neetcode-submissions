class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = collections.deque() #index
        l = r = 0

        while r < len(nums):
            # right value is less than what we are inserting
            while q and nums[q[-1]] < nums[r]:
                # pop the right most value
                q.pop()

            q.append(r)

            # if value is greater than the left most value in the deque
            if l > q[0]:
                #remove left value from window
                q.popleft()
            
            if (r+1) >= k:
                output.append(nums[q[0]])
                l += 1
            
            r += 1
        
        return output
