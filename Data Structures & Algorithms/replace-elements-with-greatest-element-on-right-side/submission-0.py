class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
# [2,4,5,3,1,2]
# start from end
# i = 5, max = 2, replace with -1
# i = 4, max = 2, replace 1 with 2
# i = 3, max = 3, replace 3 with 2
# i = 2, max = 5, replace 5 with 3
# i = 1, max = 5, replace 4 with 5
# i = 0, max = 5, replace 2 with 5

        maxVal = -1
        r = len(arr) - 1
        while r >= 0:
            newMax = max(maxVal, arr[r])
            arr[r] = maxVal
            maxVal = newMax 
            # print("Curr", arr)
            r-=1
        return arr

        


        