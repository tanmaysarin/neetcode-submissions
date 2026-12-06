class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""

        for char in s:
            if char.isalnum():
                word += char
        
        return word.lower() == word[::-1].lower()