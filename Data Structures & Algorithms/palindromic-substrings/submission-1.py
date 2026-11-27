class Solution:
    def countSubstrings(self, s: str) -> int:
        resStr = ""
        resLen = 0
        resCount = 0

        for i in range(len(s)):

            #odd length
            l, r = i, i
            while l>=0 and r < len(s) and s[l] == s[r]:
                if (r-l+1) > resLen:
                    resStr = s[l:r+1]
                    resLen = r-l+1
                    
                l -= 1
                r += 1
                resCount += 1
            
            #even length
            l, r = i, i+1
            while l>=0 and r < len(s) and s[l] == s[r]:
                if (r-l+1) > resLen:
                    resStr = s[l:r+1]
                    resLen = r-l+1
                l -= 1
                r += 1
                resCount += 1

        return resCount

                    
