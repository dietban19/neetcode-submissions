# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def dfs(root, arr):
            if not root:
                return
            if not root.left and not root.right:
                arr.append(root.val)
                return
            dfs(root.left, arr)
            dfs(root.right, arr)        

        children1, children2 = [], []
        dfs(root1, children1)
        dfs(root2, children2)
        if children1 == children2:
            return True
        return False