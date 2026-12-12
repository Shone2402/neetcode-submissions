class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        n=len(s)
        ans_start,ans_len=0,1
        for i in range(len(s)):
            l,r=i-1,i+1
            while l>=0 and r<n and s[l]==s[r]:
                if r-l+1>ans_len:
                    ans_start,ans_len=l,r-l+1
                l ,r = l-1,r+1

            l,r=i,i+1
            while l>=0 and r<n and s[l]==s[r]:
                if r-l+1>ans_len:
                    ans_start,ans_len=l,r-l+1
                l ,r = l-1,r+1

        return s[ans_start:ans_start+ans_len]
            

            
            