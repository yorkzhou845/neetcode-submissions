# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:#iterative dfs
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        stack = [(root, 0)]#node and depth
        res = []#index represnets the depth. first encounter from right side DFS first
        while stack:
            node, depth = stack.pop() 
            if not node: continue

            if depth == len(res):#new value
                res.append(node.val)

            if node.left: stack.append((node.left, depth+1))
            if node.right: stack.append((node.right, depth+1))#right needs to go in last because LIFO

        return res

        