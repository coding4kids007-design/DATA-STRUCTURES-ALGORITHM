
# Given an undirected graph, print all connected components
# line by line.
# Python program to print connected components in an undirected graph


class Graph:

    # Initialize class variables
    def __init__(self, V):

        self.V = V
        self.adj = [[] for i in range(V)]

    # DFS Utility function
    def DFSUtil(self, temp, v, visited):

        # Mark the current vertex as visited
        visited[v] = True

        # Store the vertex in the list
        temp.append(v)

        # Repeat for all vertices adjacent to this vertex
        for i in self.adj[v]:

            if visited[i] == False:

                # Update the list
                temp = self.DFSUtil(temp, i, visited)

        return temp

    # Method to add an undirected edge
    def addEdge(self, v, w):

        self.adj[v].append(w)
        self.adj[w].append(v)

    # Method to retrieve connected components
    # in an undirected graph
    def connectedComponents(self):

        visited = []
        cc = []

        for i in range(self.V):
            visited.append(False)

        for v in range(self.V):

            if visited[v] == False:

                temp = []
                cc.append(self.DFSUtil(temp, v, visited))

        return cc


# Driver Code
if __name__ == "__main__":

    # Create a graph
    # 5 vertices numbered from 0 to 4

    g = Graph(5)

    g.addEdge(1, 0)
    g.addEdge(2, 3)
    g.addEdge(3, 4)

    print(g)

    cc = g.connectedComponents()

    print("Following are connected components")

    print(cc)
