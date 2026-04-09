from simulation.robot_control import pick_and_place
from recipes.recipes import RECIPES

def run_recipe(robot, name):
    for step in RECIPES[name]:
        pick_and_place(robot, step["from"], step["to"])