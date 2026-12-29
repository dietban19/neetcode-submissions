class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        curr_choice = None
        count = 0
        for i in range(len(nums)):
            if count == 0:
                curr_choice = nums[i]
                count +=1
            elif curr_choice == nums[i]:
                count += 1
            else:
                count -= 1
        return curr_choice