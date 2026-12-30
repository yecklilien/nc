class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        resIdx, resLen = 0, 0
        for i in range(n):
            plen, pidx = self.findPalindrom(i,i,s)
            if plen > resLen:
                resLen = plen
                resIdx = pidx

            plen, pidx = self.findPalindrom(i,i+1,s)
            if plen > resLen:
                resLen = plen
                resIdx = pidx
        
        return s[resIdx: resIdx + resLen]
    
    def findPalindrom(self, l,r,s):
        n = len(s)
        currLen = 0
        currIdx = 0
        while l >= 0 and r < n and s[l]==s[r]:
            currLen = r - l + 1
            currIdx = l
            l -= 1
            r += 1
        return currLen, currIdx
