# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:#keep retunrinng None until counter == 0
        counter = k
        def inOrder(root):
            nonlocal counter
            if root is None:#reach very left
                return None

            left = inOrder(root.left)
            if left is not None:#exclude0
                return left
            counter -= 1
            if counter == 0:
                return root.val
            return inOrder(root.right)#then check the right side
        return inOrder(root)
        

        