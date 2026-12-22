class Solution:
    def findMin(self, nums: List[int]) -> int:
        # ############## Sol 1
        # return min(nums)

        # SOL 2 ###############
        l = 0
        r = len(nums) - 1
        # 3,4,5,6,1,2 - mid = 5
        # 6,1,2,3,4,5 - mid = 2
        
        while l<r:
            mid = (l+r) // 2 
            print("\n", nums[l],nums[mid],nums[r])
            # [1,2]
            # l = 1, (4+5)//2 = 4, mid = 1, r = 2

            if nums[mid] < nums[r]: 
                # 5 < 2
                # 2 < 5
                print("Yes")
                r = mid
            else:
                print("no")
                l = mid+1
                print("\tleft: ", nums[l])
        print(nums[l])
        return nums[l]
        # return 0



