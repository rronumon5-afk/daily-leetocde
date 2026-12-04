class Solution:
    def countKeyChanges(self, s: str) -> int:
        total=0
        s2=s.lower()
        for i in range (len(s2)-1):
            if s2[i+1]!=s2[i]:
                total=total+1
        return total



     

        