class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        total_components = 0
        self.node_mappings = {}
        self.not_seen_components = set()
        for pair in edges:
            node_a = pair[0]
            node_b = pair[1]
            if node_a in self.node_mappings:
                self.node_mappings[node_a].append(node_b)
            else:
                self.node_mappings[node_a] = [node_b]
            if node_b in self.node_mappings:
                self.node_mappings[node_b].append(node_a)
            else:
                self.node_mappings[node_b] = [node_a]
        
        for index in range(n):
            self.not_seen_components.add(index)

        while len(self.node_mappings) > 0:
            total_components += 1
            first_item = next(iter(self.node_mappings))
            self.visited = set()
            self.dfs(first_item)


        return len(self.not_seen_components) + total_components

    def dfs(self,node):
        if node in self.visited:
            return 
        
        self.visited.add(node)

        if node in self.node_mappings:
            for child in self.node_mappings[node]:
                current_output = self.dfs(child)

            self.visited.remove(node)
            self.node_mappings.pop(node)

            if node in self.not_seen_components:
                self.not_seen_components.remove(node)

        
        
