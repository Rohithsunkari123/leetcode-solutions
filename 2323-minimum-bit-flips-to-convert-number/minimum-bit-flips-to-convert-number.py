class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        res=""
        res+=str(bin(goal^start))
        return res.count('1')
        
        