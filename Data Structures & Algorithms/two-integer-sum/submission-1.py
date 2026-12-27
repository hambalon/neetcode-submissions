class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mydick = {}
        for i in range(len(nums)):
            if nums[i] not in mydick:
                mydick[nums[i]] = i
            if (target - nums[i] in mydick and
            mydick[target - nums[i]] != i):
                return [mydick[target - nums[i]], i]
        