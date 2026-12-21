class Solution:
    def subarrayBitwiseORs(self, arr: list[int]) -> int:
        ans=set()
        curr=set()
        for num in arr:
            temp={num}
            for x in curr:
                temp.add(x|num)
            curr=temp
            ans.update(curr)
        return len(ans)
        