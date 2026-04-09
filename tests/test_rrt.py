from planning.rrt import rrt

def test_rrt():
    start = [0,0,0]
    goal = [1,1,1]
    obstacles = [[0.5,0.5,0.5]]

    result = rrt(start, goal, obstacles)
    assert result is not None