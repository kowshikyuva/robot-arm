import pybullet as p
import pybullet_data

def setup():
    p.connect(p.GUI)
    p.setGravity(0,0,-9.8)
    p.setAdditionalSearchPath(pybullet_data.getDataPath())

    p.loadURDF("plane.urdf")
    robot = p.loadURDF("kuka_iiwa/model.urdf", useFixedBase=True)

    return robot