import pybullet as p

def create_box(pos, size):
    col = p.createCollisionShape(p.GEOM_BOX, halfExtents=size)
    vis = p.createVisualShape(p.GEOM_BOX, halfExtents=size)
    return p.createMultiBody(baseMass=1,
                            baseCollisionShapeIndex=col,
                            baseVisualShapeIndex=vis,
                            basePosition=pos)