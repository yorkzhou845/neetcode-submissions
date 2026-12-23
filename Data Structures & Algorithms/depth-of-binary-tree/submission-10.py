# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:#iterative DFS
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        stack = [(root, 1)]#1 note is depth1
        m = 0#staet at 0 justin case none
        while stack:
            node, depth = stack.pop()
            if not node:
                continue
            m = max(m, depth)
            left, right = node.left, node.right
            
            if left: stack.append((left, depth+1))#only append non null
            if right: stack.append((right, depth+1))
        
        return m


            
