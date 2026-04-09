import numpy as np
import random

class Node:
    def __init__(self, pos):
        self.pos = pos
        self.parent = None

def distance(a,b):
    return np.linalg.norm(np.array(a)-np.array(b))

def rrt(start, goal, obstacles):
    tree = [Node(start)]

    for _ in range(500):
        rand = [random.uniform(-1,1), random.uniform(-1,1), random.uniform(0,1)]
        nearest = min(tree, key=lambda n: distance(n.pos, rand))

        direction = np.array(rand) - np.array(nearest.pos)
        direction = direction / np.linalg.norm(direction)
        new = np.array(nearest.pos) + 0.1*direction

        if any(distance(new, o)<0.15 for o in obstacles):
            continue

        node = Node(new.tolist())
        node.parent = nearest
        tree.append(node)

        if distance(new, goal)<0.1:
            return node

    return None

def extract_path(node):
    path=[]
    while node:
        path.append(node.pos)
        node=node.parent
    return path[::-1]