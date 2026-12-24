# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:#recursion
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def DFS(root, lower, upper):
            #the parent is the median from the 2 sides
            #left nodes min is parents min. left nodes max is parent node
            #right nodes min is parent. right nodes max is parents max
            if not root:
                return True
            if lower < root.val < upper:
                left = DFS(root.left, lower, root.val)
                right = DFS(root.right, root.val, upper)
                return left and right
            else:
                return False
        return DFS(root, float("-inf"), float("inf"))