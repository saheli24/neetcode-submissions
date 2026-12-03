class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right =  len(numbers) - 1

        while not (left > right):
            r = numbers[left] + numbers[right]
            if r == target:
                return [left + 1, right + 1]
            if r > target: 
                right -= 1
            if r < target:
                left += 1
        return []
