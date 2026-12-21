class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        for i in range(len(nums)):
            nums.remove(0)
            nums.append(0)
        """
        Do not return anything, modify nums in-place instead.
        """
        