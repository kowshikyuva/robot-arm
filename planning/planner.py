import pybullet as p
from planning.rrt import rrt, extract_path

def draw_path(path):
    for i in range(len(path)-1):
        p.addUserDebugLine(path[i], path[i+1], [1,0,0], 2)

def plan_and_draw(start, goal, obstacles):
    node = rrt(start, goal, obstacles)
    if node:
        path = extract_path(node)
        draw_path(path)
        return path
    return None