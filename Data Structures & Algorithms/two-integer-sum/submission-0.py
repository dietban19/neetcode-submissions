class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        x = {}
        for i, j in enumerate(nums):
            x[j] = i
        
        for i,j in enumerate(nums):
            diff = target - j
            if diff in nums and i!=x[diff]:
                print("\n\n",i, x[diff])
                return [i, x[diff]]