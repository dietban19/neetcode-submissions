class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dic = {}

        for i in range(len(nums)):
            if nums[i] in dic:
                diff =  i - dic[nums[i]]
                if diff <= k:
                    return True
            dic[nums[i]] = i
        return False 