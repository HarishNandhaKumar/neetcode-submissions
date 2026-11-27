class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1

        def isAlphanum(s):
            return (ord('a')<=ord(s)<=ord('z') or ord('A')<=ord(s)<=ord('Z') or
                ord('0')<=ord(s)<=ord('9'))

        while left < right:
            if not isAlphanum(s[left]):
                left += 1
            elif not isAlphanum(s[right]):
                right -= 1
            else:
                if s[left].lower() != s[right].lower():
                    return False
                left +=1 
                right -= 1

        return True
