class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        for i in range(len(nums)):
            prev_num = None
            for j in range(len(nums)):
                if (nums[j] == prev_num):
                    nums.pop(j)
                    break

                prev_num = nums[j]

        return len(nums)
