"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:#BFS
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None
        #no need to creaet an adjacency graph
        stack = [node]#
        seen = {node: Node(node.val)}#holds mapping of old: new. need the mapping because in future need to know where old node mapepd to

        while stack:#add neighbors to popped value then clone neighbors
            old = stack.pop()
            new = seen[old]#popped val will always have been in seen because clone each neighbor 
            #new.neighbors = old.neighbors. This makes both nodes share the same neighbor list containing original nodes, violating the deep-copy requirement.
            for neighbor in old.neighbors:
                if neighbor in seen:#already cloned the node mapped to another already
                    clone = seen[neighbor]#the already cloned node
                    new.neighbors.append(clone)
                    #clone.neighbors.append(new). this will cause duplicated. only do 1 direction at a time
                else:
                    clone = Node(neighbor.val)
                    new.neighbors.append(clone)
                    seen[neighbor] = clone#register mapping to seen
                    stack.append(neighbor)#only append on first discovery
        return seen[node]#cloned
        