class Solution:
    def reverseString(self, s: List[str]) -> None:
        i=0
        j=len(s)-1
        def rev(i,j):
            if i>=j:
                return s
            s[i],s[j]=s[j],s[i]
            rev(i+1,j-1)
        return rev(i,j)