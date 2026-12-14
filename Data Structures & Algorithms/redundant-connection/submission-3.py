class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        self.seen_nodes = []
        for i in range(len(edges)+1):
            self.seen_nodes.append(i)


        for edge in edges:
            node_1 = edge[0]
            node_2 = edge[1]
            node_1_set = self.find(node_1)
            node_2_set = self.find(node_2)
            if node_1_set == node_2_set:
                return edge
            
            self.seen_nodes[node_1_set] = node_2_set

        return []
    
    def find(self, x):
        if self.seen_nodes[x] == x:
            return x
        self.seen_nodes[x] = self.find(self.seen_nodes[x])
        return self.seen_nodes[x]
        