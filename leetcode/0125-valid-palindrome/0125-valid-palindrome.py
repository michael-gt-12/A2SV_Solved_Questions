class Solution:
    def isPalindrome(self, s: str) -> bool:
        characters = []
        for char in s:
            if char.isalnum():
                characters.append(char.lower())

        characters = "".join(characters)

        left = 0
        right = len(characters)-1    
        while left <= right:
            if characters[left]== characters[right]:
                right -= 1
                left += 1
            else:
                return False
        else:
            return True    