# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root==None:
            return []
        q=[root]
        res=[]
        while q:
            l=[]
            n=len(q)
            for i in range(n):
                a=q.pop(0)
                l.append(a.val)
                if a.left :
                    q.append(a.left)
                if a.right:
                    q.append(a.right)
            res.append(l)
        return res
        