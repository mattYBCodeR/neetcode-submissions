class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i, n in enumerate(nums):
            diff = target - n
            print('This is n', n)
            print(diff)
            if diff in map:
                return [map[diff], i]
            map[n] = i

        return []
