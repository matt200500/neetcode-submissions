class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        self.node_mappings = {}
        for pair in edges:
            node = pair[0]
            second_node = pair[1]
            if node in self.node_mappings:
                self.node_mappings[node].append(second_node)
            else:
                self.node_mappings[node] = [second_node]
            
            if second_node in self.node_mappings:
                self.node_mappings[second_node].append(node)
            else:
                self.node_mappings[second_node] = [node]
            
        self.visited = set() 
        output = self.dfs(0,-1)
        if output == False:
            return False
        
        if len(self.visited) < n:
            return False
        return True
    def dfs(self,node,parent) -> bool:
        if node in self.visited:
            return False
        
        self.visited.add(node)

        if node in self.node_mappings:
            output = True
            for child in self.node_mappings[node]:
                if child != parent:
                    new_output = self.dfs(child,node)
                    if new_output == False:
                        output = False
                        return False
            if output == False:
                return False

        return True
        
        