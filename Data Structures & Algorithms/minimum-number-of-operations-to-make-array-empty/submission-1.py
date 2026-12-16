class Solution:
    def minOperations(self, nums: List[int]) -> int:
        myNums = {}
        for i in nums:
            myNums[i] = myNums.get(i,0) + 1
        operations = 0
        for i in myNums.values():
            if i == 1: 
                return -1
            elif i % 3 == 0:
                operations += i // 3
            else:
                operations += i // 3 + 1
        return operations