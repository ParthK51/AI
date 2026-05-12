import heapq

# Heuristic function (Manhattan Distance)
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) 

def a_star(grid, start, goal):
    rows, cols = len(grid), len(grid[0])

    # Priority queue (f_cost, node)
    open_list = []
    heapq.heappush(open_list, (0, start))

    # To track path
    parent = {}
    
    # Cost from start
    g_cost = {start: 0}

    # Directions (Up, Down, Left, Right)
    moves = [(-1,0), (1,0), (0,-1), (0,1)]

    while open_list:
        _, current = heapq.heappop(open_list)

        # Goal reached
        if current == goal:
            path = []
            while current in parent:
                path.append(current)
                current = parent[current]
            path.append(start)
            return path[::-1]

        # Explore neighbors
        for dx, dy in moves:
            x, y = current[0] + dx, current[1] + dy
            neighbor = (x, y)

            # Check valid move
            if 0 <= x < rows and 0 <= y < cols and grid[x][y] == 0:

                new_g = g_cost[current] + 1

                if neighbor not in g_cost or new_g < g_cost[neighbor]:
                    g_cost[neighbor] = new_g
                    f_cost = new_g + heuristic(neighbor, goal)

                    heapq.heappush(open_list, (f_cost, neighbor))
                    parent[neighbor] = current

    return None


# ---------------- MAIN ----------------

grid = [
    [0, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]

start = (0, 0)
goal = (3, 3)

path = a_star(grid, start, goal)

print("Shortest Path:", path)