class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        new_arr = [None]*len(nums)
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                new_arr[k] = nums[i]
                k += 1
        nums[:] = new_arr
        return k
        
        