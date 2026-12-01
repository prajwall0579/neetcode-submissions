class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        h={}
        i=0
        j=0
        max_length=0
        max_freq=0

        for j in range(len(s)):
            h[s[j]]=h.get(s[j],0)+1
            max_freq=max(max_freq,h[s[j]])

            while (j-i+1)-max_freq>k:
                h[s[i]]-=1
                i+=1
            max_length=max(max_length,j-i+1)
        return max_length
