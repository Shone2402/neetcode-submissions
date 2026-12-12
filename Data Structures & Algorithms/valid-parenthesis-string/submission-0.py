class Solution:
    def checkValidString(self, s: str) -> bool:
        
        left_max,left_min=0,0
        
        for i in range(len(s)):
            if s[i]=="(":
                left_max+=1
                left_min+=1
            elif s[i]=='*':
                left_max+=1
                left_min-=1
            elif s[i]==")":
                left_max-=1
                left_min-=1
            if left_max<0:
                return False
            left_min=max(0,left_min)
        
        if left_min==0:
            return True
        return False
