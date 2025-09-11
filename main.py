import time
import uuid
from flask import Flask, render_template, jsonify
import json
import random
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5 import QtWebEngineWidgets
from PyQt5.QtCore import QUrl
import threading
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

    def __json__(self):
        return {key: self.graph[key].__json__() for key in self.graph}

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
    def __json__(self):
        return {"data": self.data, "key": self.key, "neighbors": [n.key for n in self.neighbors]}


class DisplayGraph(QMainWindow):
    def __init__(self, graph):
        super().__init__()
        self.graph = graph

        # Start Flask in a background thread
        threading.Thread(target=self.display, daemon=True).start()

        self.setWindowTitle("Graph visualisation")
        view = QtWebEngineWidgets.QWebEngineView()
        view.load(QUrl('http://127.0.0.1:5000'))

        self.setCentralWidget(view)

    def display(self):
        app = Flask(__name__)

        @app.route('/')
        def index():
            return render_template('graph.html')

        @app.route('/get_data')
        def get_data():
            return jsonify(self.graph.__json__())

        # Disable reloader for thread safety
        app.run(debug=False, use_reloader=False)


def random_name(length=6):
    consonants = "bcdfghjklmnpqrstvwxyz"
    vowels = "aeiou"
    name = ""
    for i in range(length):
        if i % 2 == 0:
            name += random.choice(consonants)
        else:
            name += random.choice(vowels)
    return name.capitalize()
if __name__ == "__main__":
    num_nodes = 1000
    num_edges = 800

    names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Heidi", "Ivan", "Judy"]

    node_list = [Node(random_name(random.randint(4, 9))) for i in range(num_nodes)]
    g = Graph()

    # Ensure all nodes are connected by creating a spanning tree first
    for i in range(1, num_nodes):
        u = i
        v = random.randint(0, i - 1)
        g.addEdge(node_list[u], node_list[v])

    edges = set()
    # Add the spanning tree edges to the set to avoid duplicates
    for i in range(1, num_nodes):
        edge = tuple(sorted((i, v)))
        edges.add(edge)

    # Add remaining random edges
    while len(edges) < num_edges:
        u, v = random.sample(range(num_nodes), 2)
        edge = tuple(sorted((u, v)))
        if edge not in edges:
            g.addEdge(node_list[u], node_list[v])
            edges.add(edge)

    #g.BFS(node_list[1])

    #DisplayGraph(g).display()
    app = QApplication([])


    window = DisplayGraph(g)
    window.show()


    app.exec()
