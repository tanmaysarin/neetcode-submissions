class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""
        s = s.lower()

        for char in s:
            if char.isalnum():
                word += char
        
        return word == word[::-1]