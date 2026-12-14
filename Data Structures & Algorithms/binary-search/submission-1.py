class Solution:
    def search(self, nums: List[int], target: int) -> int:
        nums.sort()
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + ( (right - left) // 2)
            print(left, right, mid)

            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else: 
                print("MID: ", mid)
                return mid
        return -1