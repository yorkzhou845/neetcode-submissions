# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:#empty so true
            return True
        if not root:#no subtress possible
            return False
        if self.sameTree(root, subRoot): return True

        return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))#compare each with subRoot constnatly
        
    def sameTree(self, root, subRoot):
        if root is None and subRoot is None:
            return True
        elif root is None: 
            return False
        elif subRoot is None:
            return False
        
        left = self.sameTree(root.left, subRoot.left)
        right = self.sameTree(root.right, subRoot.right)

        if root.val == subRoot.val and left and right:
            return True
        else: 
            return False    

        

        
         


        