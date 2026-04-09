import pybullet as p
import time
import random
from kinematics.ik import compute_ik
from simulation.shared_data import robot_state

EE_INDEX = 6
trajectory = []

def move(robot, target):
    joints = compute_ik(robot, EE_INDEX, target)

    for _ in range(80):
        for i in range(len(joints)):
            p.setJointMotorControl2(
                robot,
                i,
                p.POSITION_CONTROL,
                joints[i],
                force=500
            )

        pos = p.getLinkState(robot, EE_INDEX)[0]

        # 🔴 Update dashboard data
        robot_state["x"] = round(pos[0], 3)
        robot_state["y"] = round(pos[1], 3)
        robot_state["z"] = round(pos[2], 3)
        robot_state["steps"] += 1
        robot_state["status"] = "Moving"

        trajectory.append(pos)

        p.stepSimulation()
        time.sleep(0.01)


def pour_effect(pos):
    for _ in range(30):
        x_offset = random.uniform(-0.02, 0.02)
        y_offset = random.uniform(-0.02, 0.02)

        drop_pos = [
            pos[0] + x_offset,
            pos[1] + y_offset,
            pos[2] + 0.15
        ]

        sphere_id = p.loadURDF("sphere_small.urdf", drop_pos)

        p.resetBaseVelocity(sphere_id, [0, 0, -1])


def pick_and_place(robot, start, end):
    move(robot, [start[0], start[1], start[2] + 0.2])
    move(robot, [start[0], start[1], start[2] + 0.05])
    time.sleep(0.5)

    move(robot, [start[0], start[1], start[2] + 0.3])
    move(robot, [end[0], end[1], end[2] + 0.3])
    move(robot, [end[0], end[1], end[2] + 0.1])

    pour_effect(end)
    time.sleep(0.5)