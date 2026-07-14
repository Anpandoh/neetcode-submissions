class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        tree = {}
        for edge in edges:
            tree[edge[0]] = tree.get(edge[0], []) + [edge[1]]
            tree[edge[1]] = tree.get(edge[1], []) + [edge[0]]
        
        visited = set()
        #dfs
        def dfs(currNode, parent):
            visited.add(currNode)
            for nodes in tree.get(currNode, []):
                if nodes != parent:
                    if nodes in visited:
                        return False
                    if not dfs(nodes, currNode):
                            return False
            
            return True


        return dfs(0, None) and len(visited) == n