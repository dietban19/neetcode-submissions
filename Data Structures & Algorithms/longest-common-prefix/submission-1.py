class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs: return ""  # Return empty string if list is empty
        prefix = strs[0]  # Assume first string as the initial prefix
        for string in strs[1:]:  # Iterate over the list starting from the second string
            while not string.startswith(prefix):  # While the current string doesn't start with the prefix
                prefix = prefix[:-1]  # Reduce the prefix by one character from the end
                if not prefix: return ""  # If the prefix becomes empty, return empty string
        return prefix  # Return the longest common prefix found