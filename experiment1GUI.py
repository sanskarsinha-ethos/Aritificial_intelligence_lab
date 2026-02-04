import tkinter as tk
from tkinter import messagebox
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


class WaterJugGUI:
    def __init__(self, root):
        self.root = root
        root.title("Water Jug Problem - BFS / DFS")
        
        tk.Label(root, text="Capacity Jug A:").grid(row=0, column=0, sticky="e")
        tk.Label(root, text="Capacity Jug B:").grid(row=1, column=0, sticky="e")
        tk.Label(root, text="Target Amount:").grid(row=2, column=0, sticky="e")
        
        self.cap_a_entry = tk.Entry(root)
        self.cap_b_entry = tk.Entry(root)
        self.target_entry = tk.Entry(root)
        
        self.cap_a_entry.grid(row=0, column=1)
        self.cap_b_entry.grid(row=1, column=1)
        self.target_entry.grid(row=2, column=1)
        
        self.method_var = tk.StringVar(value="BFS")
        tk.Radiobutton(root, text="BFS", variable=self.method_var,
                       value="BFS").grid(row=3, column=0)
        tk.Radiobutton(root, text="DFS", variable=self.method_var,
                       value="DFS").grid(row=3, column=1)
        
        self.solve_button = tk.Button(root, text="Solve", command=self.solve)
        self.solve_button.grid(row=4, column=0, columnspan=2, pady=5)
        
        self.canvas = tk.Canvas(root, width=400, height=200, bg="white")
        self.canvas.grid(row=5, column=0, columnspan=2, pady=10)
        
        self.status_label = tk.Label(root, text="Status: Ready")
        self.status_label.grid(row=6, column=0, columnspan=2)
        
        self.animation_path = []
        self.animation_index = 0
    
    def solve(self):
        try:
            cap_a = int(self.cap_a_entry.get())
            cap_b = int(self.cap_b_entry.get())
            target = int(self.target_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid integer values.")
            return
        
        if target > max(cap_a, cap_b):
            messagebox.showerror("Error", "Target cannot be greater than both jug capacities.")
            return
        
        if self.method_var.get() == "BFS":
            path = bfs_water_jug(cap_a, cap_b, target)
        else:
            path = bfs_water_jug(cap_a, cap_b, target)
        
        if not path:
            self.status_label.config(text="Status: No solution found.")
            return
        
        self.animation_path = path
        self.animation_index = 0
        self.status_label.config(text=f"Status: Solution found with {len(path)-1} steps.")
        self.animate_step()
    
    def animate_step(self):
        if self.animation_index >= len(self.animation_path):
            return
        state = self.animation_path[self.animation_index]
        self.draw_state(state)
        self.animation_index += 1
        self.root.after(800, self.animate_step)
    
    def draw_state(self, state):
        x, y = state
        self.canvas.delete("all")
        cap_a = int(self.cap_a_entry.get())
        cap_b = int(self.cap_b_entry.get())
        
        self.canvas.create_rectangle(50, 30, 120, 180)
        if cap_a > 0:
            height_a = int((x / cap_a) * 150)
        else:
            height_a = 0
        self.canvas.create_rectangle(50, 180 - height_a, 120, 180, fill="lightblue")
        self.canvas.create_text(85, 190, text=f"A: {x}/{cap_a}")
        
        self.canvas.create_rectangle(250, 30, 320, 180)
        if cap_b > 0:
            height_b = int((y / cap_b) * 150)
        else:
            height_b = 0
        self.canvas.create_rectangle(250, 180 - height_b, 320, 180, fill="lightgreen")
        self.canvas.create_text(285, 190, text=f"B: {y}/{cap_b}")
        
        self.canvas.create_text(200, 20, text=f"Step {self.animation_index}: State {state}")


if __name__ == "__main__":
    root = tk.Tk()
    app = WaterJugGUI(root)
    root.mainloop()