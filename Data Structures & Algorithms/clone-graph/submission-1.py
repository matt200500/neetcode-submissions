"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        
        self.seen_nodes = dict()
        original_node = Node()
        original_node.val = node.val
        self.seen_nodes[original_node.val] = original_node

        if node.neighbors != None:
            original_node.neighbors = []
            for neighbor in node.neighbors:
                node = self.create_node(neighbor.val,neighbor.neighbors)
                original_node.neighbors.append(node)
        
        return original_node

    def create_node(self,val,neighbors) -> Optional['Node']:
        if val in self.seen_nodes:
            return self.seen_nodes[val]

        current_node = Node()
        current_node.val = val
        self.seen_nodes[val] = current_node

        if neighbors != None:
            current_node.neighbors = []
            for neighbor in neighbors:
                node = self.create_node(neighbor.val,neighbor.neighbors)
                current_node.neighbors.append(node)
        return current_node
            


        