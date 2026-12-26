
class graph:

    def __init__(self, n):

        self.n = n
        self.adj = [[] for i in range(n)]

    # Create an edge between two vertices
    def createEdge(self, x, y):

        self.adj[x-1].append(y-1)
        self.adj[y-1].append(x-1)

    # DFS Utility function
    def DFS_Util(self, src, visited, res):

        res.append(src)
        visited[src] = True

        for node in self.adj[src]:

            if visited[node] == False:

                self.DFS_Util(node, visited, res)

    # Depth First Search
    def DFS(self, src):

        visited = [False] * self.n
        res = []

        self.DFS_Util(src, visited, res)

        return res


# Main program

n = int(input("Enter the number of nodes you want - "))

g = graph(n)

m = int(input("Enter the number of edges you want - "))

for i in range(m):

    x, y = map(int, input().split())

    g.createEdge(x, y)


result = g.DFS(0)

print(result)
