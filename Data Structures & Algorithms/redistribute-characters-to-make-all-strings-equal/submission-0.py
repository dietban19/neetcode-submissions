class Solution:
    def makeEqual(self, words: List[str]) -> bool:


        char_count = {}
        # Counting frequency of each character in all strings
        for word in words:
            for c in word:
                char_count[c] = char_count.get(c, 0) + 1
        
        num_words = len(words)
        # Checking if each character's frequency is divisible by the number of strings
        for count in char_count.values():
            if count % num_words != 0:
                return False
        
        return True  # All characters are evenly distributable