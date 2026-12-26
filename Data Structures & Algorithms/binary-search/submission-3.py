class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # mid 
        l, r = 0, len(nums) - 1 
        while l <= r:
            mid = (l+r)//2
            print(l,mid,r)
            if nums[mid] > target: # 4 > 2 --- r = mid
                r = mid - 1
            elif nums[mid] < target:
                l = mid + 1
            else:
                return mid
        return -1

