class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        nums.sort()
        max_gap=0
        for i in range(1,len(nums)):
            gap=nums[i]-nums[i-1]
            if gap > max_gap:
                max_gap=gap
        return max_gap
        
