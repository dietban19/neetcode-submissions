class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dic = set()
        i = 0
        for j in range(len(nums)):
            if j-i > k:
                dic.remove(nums[i])
                i +=1
            if nums[j] in dic:
                return True

            dic.add(nums[j])
        return False