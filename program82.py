graph={
    'A':['B','C'],
    'B':['D'],
    'C':['E'],
    'D':['F'],
    'E':[],
    'F':[]
}
visited=set();
def dfs(node):
    if node not in visited:
        print(node,end=" ")
        visited.add(node)
        for i in graph[node]:
            dfs(i)
dfs('A')