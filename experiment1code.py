from collections import deque


def get_neighbors(state, cap_a, cap_b):
    x, y = state
    neighbors = []
    neighbors.append((cap_a, y))
    neighbors.append((x, cap_b))
    neighbors.append((0, y))
    neighbors.append((x, 0))
    pour_to_b = min(x, cap_b - y)
    neighbors.append((x - pour_to_b, y + pour_to_b))
    pour_to_a = min(y, cap_a - x)
    neighbors.append((x + pour_to_a, y - pour_to_a))
    return neighbors


def bfs_water_jug(cap_a, cap_b, target):
    start = (0, 0)
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    while queue:
        state = queue.popleft()
        x, y = state
        if x == target or y == target:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            path.reverse()
            return path
        for n in get_neighbors(state, cap_a, cap_b):
            if n not in visited:
                visited.add(n)
                parent[n] = state
                queue.append(n)
    return None


def dfs_water_jug(cap_a, cap_b, target):
    start = (0, 0)
    stack = [start]
    visited = {start}
    parent = {start: None}
    while stack:
        state = stack.pop()
        x, y = state
        if x == target or y == target:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            path.reverse()
            return path
        for n in get_neighbors(state, cap_a, cap_b):
            if n not in visited:
                visited.add(n)
                parent[n] = state
                stack.append(n)
    return None


if __name__ == "__main__":
    cap_a = 3
    cap_b = 5
    target = 4
    print("BFS solution path:")
    bfs_path = bfs_water_jug(cap_a, cap_b, target)
    print(bfs_path)
    print("\nDFS solution path:")
    dfs_path = dfs_water_jug(cap_a, cap_b, target)
    print(dfs_path)