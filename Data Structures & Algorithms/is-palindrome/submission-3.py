class Solution:
    def isPalindrome(self, s: str) -> bool:
        a,b = 0, len(s) - 1

        while a < b:
            if not self.isAlpha(s[a]):
                a += 1
            elif not self.isAlpha(s[b]):
                b -= 1
            else:
                if s[a].lower() != s[b].lower():
                    return False
                a += 1
                b -= 1
        
        return True
    
    def isAlpha(self, word):
        return word.isalnum()
                