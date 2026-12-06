class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        p1, p2 = 0, len(numbers)-1

        while (p1 < p2):
            add = numbers[p1] + numbers[p2]
            if add == target:
                return [p1+1, p2+1]
            elif add > target:
                p2 -= 1
            elif add < target:
                p1 += 1
            