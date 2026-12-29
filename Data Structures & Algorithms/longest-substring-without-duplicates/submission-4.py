class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        existing_letters = {}
        max_sub_arr = 0
        left = 0

        for right in range(len(s)):
            # print("Existing: ", existing_letters)
            if s[right] in existing_letters:
                # print(s[right], "in existing")
                new_index = existing_letters[s[right]]+1
                # print("new index is: ", new_index, 'left is', left)
                left = max(left, new_index)
            curr_sub_arr_length = right-left+1
            max_sub_arr = max(max_sub_arr, curr_sub_arr_length)
            existing_letters[s[right]] = right
        return max_sub_arr
        