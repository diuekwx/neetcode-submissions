class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res = []
        l, r = 0, len(numbers) - 1
        while l < r:
            added = numbers[l] + numbers[r]
            if added == target:
                res.append(l + 1)
                res.append(r + 1)
                return res
            if added <  target:
                l += 1
            else:
                r -= 1
        return res
            