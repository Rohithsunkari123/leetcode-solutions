class Solution:
    def hammingWeight(self, n: int) -> int:
        res=""
        res+=str(bin(n)[2:])
        return res.count('1')
        