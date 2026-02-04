import heapq
import math
class Graph:
    def __init__(self):
        self.edges = {}
        self.coords = {}
    def add_node(self, name, x, y):
        self.coords[name] = (x, y)
        if name not in self.edges:
            self.edges[name] = []
    def add_edge(self, u, v, cost):
        self.edges.setdefault(u, []).append((v, cost))
        self.edges.setdefault(v, []).append((u, cost))  
    def heuristic(self, a, b):
        (x1, y1) = self.coords[a]
        (x2, y2) = self.coords[b]
        return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
def greedy_best_first_search(graph, start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start))
    came_from = {start: None}
    visited = set()
    while open_list:
        _, current = heapq.heappop(open_list)
        if current in visited:
            continue
        visited.add(current)
        if current == goal:
            break
        for neighbor, cost in graph.edges.get(current, []):
            if neighbor not in visited:
                h = graph.heuristic(neighbor, goal)
                heapq.heappush(open_list, (h, neighbor))
                if neighbor not in came_from:
                    came_from[neighbor] = current
    path = []
    if goal not in came_from and goal != start:
        return None
    current = goal
    while current is not None:
        path.append(current)
        current = came_from.get(current)
    path.reverse()
    return path
def a_star_search(graph, start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start))
    came_from = {start: None}
    g_score = {start: 0}
    visited = set()
    while open_list:
        _, current = heapq.heappop(open_list)
        if current in visited:
            continue
        visited.add(current)
        if current == goal:
            break
        for neighbor, cost in graph.edges.get(current, []):
            tentative_g = g_score[current] + cost
            if tentative_g < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = tentative_g
                f = tentative_g + graph.heuristic(neighbor, goal)
                heapq.heappush(open_list, (f, neighbor))
                came_from[neighbor] = current
    path = []
    if goal not in came_from and goal != start:
        return None
    current = goal
    while current is not None:
        path.append(current)
        current = came_from.get(current)
    path.reverse()
    return path
def main():
    g = Graph()
    g.add_node("S", 0, 0)
    g.add_node("A", 1, 1)
    g.add_node("B", 1, -2)
    g.add_node("C", 5, 1)
    g.add_node("G", 6, 0)
    
    g.add_edge("S", "A", 1)
    g.add_edge("S", "B", 4)
    g.add_edge("A", "C", 2)
    g.add_edge("A", "G", 10)
    g.add_edge("B", "G", 3)
    g.add_edge("C", "G", 2)
    start, goal = "S", "G"
    gbfs_path = greedy_best_first_search(g, start, goal)
    a_star_path = a_star_search(g, start, goal)
    

    def calc_path_cost(graph, path):
        if not path or len(path) < 2:
            return 0
        cost = 0
        for i in range(len(path) - 1):
            for neighbor, edge_cost in graph.edges.get(path[i], []):
                if neighbor == path[i+1]:
                    cost += edge_cost
                    break
        return cost
    
    gbfs_cost = calc_path_cost(g, gbfs_path)
    astar_cost = calc_path_cost(g, a_star_path)
    
    print("=" * 60)
    print("GREEDY BEST-FIRST SEARCH (uses only heuristic h(n)):")
    print(f"  Path: {' -> '.join(gbfs_path)}")
    print(f"  Cost: {gbfs_cost}")
    print("\nA* SEARCH (uses f(n) = g(n) + h(n)):")
    print(f"  Path: {' -> '.join(a_star_path)}")
    print(f"  Cost: {astar_cost}")
    print("=" * 60)
    if gbfs_cost != astar_cost:
        print("\n✓ Greedy found a SUBOPTIMAL path (misled by heuristic)")
        print("✓ A* found the OPTIMAL path (considers actual cost)")
    else:
        print("\n✓ Both algorithms found the same path in this case")
if __name__ == "__main__":
    main()