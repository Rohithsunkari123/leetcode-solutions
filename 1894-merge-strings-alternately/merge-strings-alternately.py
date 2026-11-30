class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i=0
        j=0
        l1=len(word1)
        l2=len(word2)
        res=""
        while i<min(len(word1),len(word2)):
            res+=word1[i]+word2[j]
            i+=1
            j+=1
        if len(word1)<len(word2):
            res+=word2[l1:l2]
        else:
            res+=word1[l2:l1]
        return res
        