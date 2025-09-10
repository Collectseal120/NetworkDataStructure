import time
import uuid


class Graph:
    def __init__(self):
        self.graph = {}

    def addEdge(self, u, v):
        if u.key not in self.graph:
            self.graph[u.key] = u
        if v.key not in self.graph:
            self.graph[v.key] = v
        self.graph[u.key].addNeighbor(self.graph[v.key])
        self.graph[v.key].addNeighbor(self.graph[u.key])

    def BFS(self, s):
        visited = set()
        queue = []
        queue.append(s.key)
        visited.add(s.key)

        while queue:
            current = queue.pop(0)
            print(self.graph[current].data, end=" ")
            for neighbor in self.graph[current].getNeighbors():
                if neighbor.key not in visited:
                    queue.append(neighbor.key)
                    visited.add(neighbor.key)

    def __str__(self):
        result = ""
        for key in self.graph:
            result += f"{key}: {[str(neighbor) for neighbor in self.graph[key].getNeighbors()]}\n"
        return result

class Node:
    def __init__(self, data):
        self.data = data
        self.key = str(uuid.uuid4())
        self.neighbors = []

    def addNeighbor(self, neighbor_node):
        if neighbor_node not in self.neighbors:
            self.neighbors.append(neighbor_node)
            neighbor_node.neighbors.append(self)
    def getNeighbors(self):
        return self.neighbors

    def __str__(self):
        return str({"data": self.data, "key": self.key})

if __name__ == "__main__":
    node_list = [Node(i) for i in range(5)]
    g = Graph()
    g.addEdge(node_list[0], node_list[1])
    g.addEdge(node_list[0], node_list[2])
    g.addEdge(node_list[1], node_list[2])
    g.addEdge(node_list[2], node_list[0])
    g.addEdge(node_list[2], node_list[3])
    g.addEdge(node_list[3], node_list[3])

    g.BFS(node_list[1])
