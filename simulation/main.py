import pybullet as p
import time

from .environment import setup
from .objects import create_box
from .config import CONTAINER_5, PAN_2
from .metrics import Metrics
from recipes.executor import run_recipe
from simulation.robot_control import trajectory
from plot_trajectory import plot_trajectory

# SETUP
robot = setup()

create_box(CONTAINER_5, [0.05]*3)
create_box(PAN_2, [0.1, 0.1, 0.02])

metrics = Metrics()
metrics.start()

# RUN
run_recipe(robot, "veg_curry")

metrics.end()
metrics.report()

# CAMERA
def update_camera(target):
    p.resetDebugVisualizerCamera(1.2, 45, -30, target)

p.addUserDebugText("Task Completed!", [0,0,1], [0,1,0], 2)

end_time = time.time() + 5

while p.isConnected() and time.time() < end_time:
    ee_pos = p.getLinkState(robot, 6)[0]
    update_camera(ee_pos)

    p.stepSimulation()
    time.sleep(0.01)

p.disconnect()
print("Simulation Completed 🎯")

plot_trajectory(trajectory)