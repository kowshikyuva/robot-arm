import pybullet as p

def compute_ik(robot, ee_index, target):
    return p.calculateInverseKinematics(robot, ee_index, target)