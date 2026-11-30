# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res=[]
        if not root:
            return []
        q=deque([root])
        while q:
            level=[]
            for _ in range(len(q)):
                d=q.popleft()
                level.append(d.val)
                if d.left:
                    q.append(d.left)
                if d.right:
                    q.append(d.right)
            res.append(level[-1])
        return res                
        