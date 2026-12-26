
# Given a directed graph, check whether the graph contains a cycle or not.
# Return True if the graph contains at least one cycle,
# otherwise return False.

from collections import defaultdict


class Graph:

    def __init__(self, vertices):

        self.graph = defaultdict(list)
        self.V = vertices

    # Add an edge to the graph
    def addEdge(self, u, v):

        self.graph[u].append(v)

    # DFS utility function to detect cycle
    def isCyclicUtil(self, v, visited, recStack):

        # Mark current node as visited and
        # add it to recursion stack
        visited[v] = True
        recStack[v] = True

        # Recur for all neighbours
        for neighbour in self.graph[v]:

            if visited[neighbour] == False:

                if self.isCyclicUtil(
                    neighbour, visited, recStack
                ) == True:

                    return True

            elif recStack[neighbour] == True:

                return True

        # Remove node from recursion stack
        recStack[v] = False

        return False

    # Returns True if graph is cyclic, otherwise False
    def isCyclic(self):

        visited = [False] * (self.V + 1)
        recStack = [False] * (self.V + 1)

        for node in range(self.V):

            if visited[node] == False:

                if self.isCyclicUtil(
                    node, visited, recStack
                ) == True:

                    return True

        return False


# -----------------------------------
# Example 1
# -----------------------------------

g = Graph(4)

g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(1, 2)
g.addEdge(2, 0)
g.addEdge(2, 3)
g.addEdge(3, 3)

if g.isCyclic() == True:
    print("Graph has a cycle")

else:
    print("Graph has no cycle")


# -----------------------------------
# Example 2
# -----------------------------------

g1 = Graph(4)

g1.addEdge(0, 1)
g1.addEdge(0, 2)
g1.addEdge(1, 2)
g1.addEdge(2, 0)
g1.addEdge(2, 3)
g1.addEdge(3, 3)

if g1.isCyclic() == True:
    print("Graph has a cycle")

else:
    print("Graph has no cycle")
