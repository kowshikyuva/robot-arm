import matplotlib.pyplot as plt

def plot_trajectory(traj):
    x=[p[0] for p in traj]
    y=[p[1] for p in traj]

    plt.plot(x,y)
    plt.title("Robot Path")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()