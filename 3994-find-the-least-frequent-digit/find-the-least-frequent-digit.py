class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        freq={}
        n=list(map(int,str(n)))
        for i in n:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1    

        smallest=min(freq.values())
        for i in sorted(freq):
            if freq[i]==smallest:
                return int(i)       
