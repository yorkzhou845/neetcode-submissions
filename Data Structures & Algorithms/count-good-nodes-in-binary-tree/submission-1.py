# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:#iteraties dfs
    def goodNodes(self, root: TreeNode) -> int:
        stack = [(root, root.val)]#node, max along that path
        res = 0
        while stack:
            node, m = stack.pop()
            if not node: continue
            if node.val >= m:#good node
                res += 1
                stack.append((node.left, node.val))
                stack.append((node.right, node.val))
            else:#not
                stack.append((node.left, m))
                stack.append((node.right, m))
            
        return res
                