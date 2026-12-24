# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:#recursive
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, curr_max):
            if root is None:
                return 0#return the total along the path
            if root.val >= curr_max:
                left = dfs(root.left, root.val)
                right = dfs(root.right, root.val) 
                return 1 + left + right
            else:
                left = dfs(root.left, curr_max)
                right = dfs(root.right, curr_max)
                return left + right
        return dfs(root, root.val)

