class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        end={}
        for i in range(len(s)):
            end[s[i]]=i

        ans=[]
        start=0
        curr_end=end[s[0]]
        for i in range(len(s)):
            if i>curr_end:
                ans.append(curr_end-start+1)
                start=i
            curr_end=max(end[s[i]],curr_end)
        ans.append(curr_end-start+1)

        return ans
        