# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:#iterative BFS
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        queue = deque()#[(node, depth)]
        queue.append((root,1))
        
        m = 0
        while queue:
            node, depth = queue.popleft()
            if not node: continue

            m = max(m, depth)
            left, right = node.left, node.right
            if left: queue.append((left, depth+1))#only append non null
            if right: queue.append((right, depth+1))

        return m
        