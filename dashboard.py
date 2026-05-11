import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
import heapq

# ====================================
# GRAPH
# ====================================

graph = {
    "Library": {"Hallway": 2, "Classroom": 4},
    "Hallway": {"Library": 2, "Dungeon": 5, "Tower": 3, "Great Hall": 2},
    "Dungeon": {"Hallway": 5, "Great Hall": 2},
    "Tower": {"Hallway": 3},
    "Great Hall": {"Hallway": 2, "Dungeon": 2, "Classroom": 3},
    "Classroom": {"Library": 4, "Great Hall": 3}
}

# ====================================
# ICONS
# ====================================

icons = {
    "Library": "📚",
    "Hallway": "🚪",
    "Dungeon": "🕯️",
    "Tower": "🏰",
    "Great Hall": "🍽️",
    "Classroom": "🎓"
}

# ====================================
# BFS
# ====================================

def bfs(graph, start, end):

    queue = deque([[start]])
    visited = set()

    while queue:

        path = queue.popleft()
        node = path[-1]

        if node == end:
            return path

        if node not in visited:

            visited.add(node)

            for neighbor in graph[node]:

                new_path = list(path)
                new_path.append(neighbor)

                queue.append(new_path)

    return []

# ====================================
# DFS
# ====================================

def dfs(graph, start, visited=None, result=None):

    if visited is None:
        visited = set()

    if result is None:
        result = []

    visited.add(start)
    result.append(start)

    for neighbor in graph[start]:

        if neighbor not in visited:
            dfs(graph, neighbor, visited, result)

    return result

# ====================================
# DIJKSTRA
# ====================================

def dijkstra(graph, start, end):

    pq = [(0, start, [])]
    visited = set()

    while pq:

        cost, node, path = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)

        path = path + [node]

        if node == end:
            return path, cost

        for neighbor, weight in graph[node].items():

            if neighbor not in visited:
                heapq.heappush(
                    pq,
                    (cost + weight, neighbor, path)
                )

    return [], 0

# ====================================
# MST - PRIM
# ====================================

def mst_prim(graph, start):

    visited = set([start])

    edges = []
    mst_edges = []

    total_cost = 0

    for neighbor, weight in graph[start].items():

        heapq.heappush(
            edges,
            (weight, start, neighbor)
        )

    while edges:

        weight, frm, to = heapq.heappop(edges)

        if to not in visited:

            visited.add(to)

            mst_edges.append((frm, to, weight))

            total_cost += weight

            for next_neighbor, next_weight in graph[to].items():

                if next_neighbor not in visited:

                    heapq.heappush(
                        edges,
                        (next_weight, to, next_neighbor)
                    )

    return mst_edges, total_cost

# ====================================
# WINDOW
# ====================================

root = tk.Tk()

root.title("Hogwarts Magic Route Finder")

root.geometry("1250x760")

root.configure(bg="#0f172a")

# ====================================
# TITLE
# ====================================

title = tk.Label(
    root,
    text="🏰 HOGWARTS MAGIC ROUTE FINDER 🪄",
    font=("Helvetica", 28, "bold"),
    bg="#0f172a",
    fg="gold"
)

title.pack(pady=15)

# ====================================
# MAIN FRAME
# ====================================

main_frame = tk.Frame(root, bg="#0f172a")

main_frame.pack(fill="both", expand=True)

# ====================================
# LEFT PANEL
# ====================================

left_panel = tk.Frame(
    main_frame,
    bg="#111827",
    width=320
)

left_panel.pack(side="left", fill="y")

# ====================================
# HEADING
# ====================================

heading = tk.Label(
    left_panel,
    text="Magic Controls",
    font=("Arial", 20, "bold"),
    bg="#111827",
    fg="white"
)

heading.pack(pady=20)

# ====================================
# ROOM SELECT
# ====================================

rooms = list(graph.keys())

tk.Label(
    left_panel,
    text="Select Start Room",
    font=("Arial", 12, "bold"),
    bg="#111827",
    fg="white"
).pack(pady=5)

start_var = tk.StringVar()

start_box = ttk.Combobox(
    left_panel,
    textvariable=start_var,
    values=rooms,
    state="readonly"
)

start_box.pack(pady=5)
start_box.current(0)

tk.Label(
    left_panel,
    text="Select Destination",
    font=("Arial", 12, "bold"),
    bg="#111827",
    fg="white"
).pack(pady=5)

end_var = tk.StringVar()

end_box = ttk.Combobox(
    left_panel,
    textvariable=end_var,
    values=rooms,
    state="readonly"
)

end_box.pack(pady=5)
end_box.current(1)

# ====================================
# RESULT BOX
# ====================================

result_box = tk.Text(
    left_panel,
    height=20,
    width=35,
    bg="#1e293b",
    fg="white",
    font=("Consolas", 11),
    bd=0
)

result_box.pack(pady=20)

# ====================================
# MAP AREA
# ====================================

map_frame = tk.Frame(main_frame, bg="#0f172a")

map_frame.pack(side="right", fill="both", expand=True)

canvas = tk.Canvas(
    map_frame,
    width=850,
    height=650,
    bg="#0b1120",
    highlightthickness=0
)

canvas.pack(pady=10)

# ====================================
# NODE POSITIONS
# ====================================

positions = {
    "Library": (650, 180),
    "Hallway": (420, 180),
    "Dungeon": (250, 420),
    "Tower": (420, 60),
    "Great Hall": (500, 420),
    "Classroom": (720, 420)
}

# ====================================
# CONNECTIONS
# ====================================

connections = [
    ("Library", "Hallway"),
    ("Library", "Classroom"),
    ("Hallway", "Dungeon"),
    ("Hallway", "Tower"),
    ("Hallway", "Great Hall"),
    ("Dungeon", "Great Hall"),
    ("Great Hall", "Classroom")
]

line_items = {}
node_items = {}

# ====================================
# DRAW MAP
# ====================================

def draw_map():

    canvas.delete("all")

    line_items.clear()
    node_items.clear()

    for a, b in connections:

        x1, y1 = positions[a]
        x2, y2 = positions[b]

        line = canvas.create_line(
            x1,
            y1,
            x2,
            y2,
            fill="white",
            width=3
        )

        line_items[(a, b)] = line
        line_items[(b, a)] = line

    for room, (x, y) in positions.items():

        oval = canvas.create_oval(
            x - 45,
            y - 45,
            x + 45,
            y + 45,
            fill="#e43f5a",
            outline="gold",
            width=4
        )

        text = canvas.create_text(
            x,
            y,
            text=f"{icons[room]}\n{room}",
            fill="white",
            font=("Helvetica", 10, "bold")
        )

        node_items[room] = (oval, text)

draw_map()

# ====================================
# RESET MAP
# ====================================

def reset_map():

    for line in line_items.values():

        canvas.itemconfig(
            line,
            fill="white",
            width=3
        )

    for room in node_items:

        oval, text = node_items[room]

        canvas.itemconfig(
            oval,
            fill="#e43f5a"
        )

# ====================================
# HIGHLIGHT PATH
# ====================================

def highlight_path(path, color):

    for room in path:

        oval, text = node_items[room]

        canvas.itemconfig(
            oval,
            fill=color
        )

    for i in range(len(path) - 1):

        a = path[i]
        b = path[i + 1]

        if (a, b) in line_items:

            canvas.itemconfig(
                line_items[(a, b)],
                fill=color,
                width=6
            )

# ====================================
# BFS BUTTON
# ====================================

def run_bfs():

    reset_map()

    result_box.delete(1.0, tk.END)

    start = start_var.get()
    end = end_var.get()

    path = bfs(graph, start, end)

    highlight_path(path, "#22c55e")

    result_box.insert(
        tk.END,
        "BFS SHORTEST PATH\n\n"
    )

    result_box.insert(
        tk.END,
        " -> ".join(path)
    )

# ====================================
# DFS BUTTON
# ====================================

def run_dfs():

    reset_map()

    result_box.delete(1.0, tk.END)

    start = start_var.get()

    order = dfs(graph, start)

    highlight_path(order, "#facc15")

    result_box.insert(
        tk.END,
        "DFS FULL TRAVERSAL\n\n"
    )

    result_box.insert(
        tk.END,
        " -> ".join(order)
    )

# ====================================
# DIJKSTRA BUTTON
# ====================================

def run_dijkstra():

    reset_map()

    result_box.delete(1.0, tk.END)

    start = start_var.get()
    end = end_var.get()

    path, cost = dijkstra(graph, start, end)

    highlight_path(path, "#3b82f6")

    result_box.insert(
        tk.END,
        "DIJKSTRA SHORTEST PATH\n\n"
    )

    result_box.insert(
        tk.END,
        " -> ".join(path)
    )

    result_box.insert(
        tk.END,
        f"\n\nTotal Cost: {cost}"
    )

# ====================================
# MST BUTTON
# ====================================

def run_mst():

    reset_map()

    result_box.delete(1.0, tk.END)

    start = start_var.get()

    mst_edges, total_cost = mst_prim(graph, start)

    used_rooms = set()

    for frm, to, weight in mst_edges:

        used_rooms.add(frm)
        used_rooms.add(to)

        canvas.itemconfig(
            line_items[(frm, to)],
            fill="#c084fc",
            width=7
        )

    for room in used_rooms:

        oval, text = node_items[room]

        canvas.itemconfig(
            oval,
            fill="#a855f7"
        )

    result_box.insert(
        tk.END,
        "MINIMUM SPANNING TREE\n\n"
    )

    for frm, to, weight in mst_edges:

        result_box.insert(
            tk.END,
            f"{frm} -> {to}   Cost: {weight}\n"
        )

    result_box.insert(
        tk.END,
        f"\nTotal MST Cost: {total_cost}"
    )

# ====================================
# RESET BUTTON
# ====================================

def clear_all():

    reset_map()

    result_box.delete(1.0, tk.END)

# ====================================
# BUTTON STYLE
# ====================================

btn_style = {
    "font": ("Arial", 12, "bold"),
    "width": 22,
    "height": 2,
    "bd": 0,
    "cursor": "hand2"
}

# ====================================
# BUTTONS
# ====================================

tk.Button(
    left_panel,
    text="🟢 Run BFS",
    bg="#22c55e",
    fg="black",
    command=run_bfs,
    **btn_style
).pack(pady=7)

tk.Button(
    left_panel,
    text="🟡 Run DFS",
    bg="#facc15",
    fg="black",
    command=run_dfs,
    **btn_style
).pack(pady=7)

tk.Button(
    left_panel,
    text="🔵 Run Dijkstra",
    bg="#3b82f6",
    fg="black",
    command=run_dijkstra,
    **btn_style
).pack(pady=7)

tk.Button(
    left_panel,
    text="🟣 Run MST",
    bg="#a855f7",
    fg="black",
    command=run_mst,
    **btn_style
).pack(pady=7)

tk.Button(
    left_panel,
    text="🔴 Reset Map",
    bg="#ef4444",
    fg="black",
    command=clear_all,
    **btn_style
).pack(pady=7)

# ====================================
# FOOTER
# ====================================

footer = tk.Label(
    root,
    text="BFS → O(V+E) | DFS → O(V+E) | Dijkstra → O((V+E) log V) | MST → O(E log V)",
    bg="#0f172a",
    fg="lightgray",
    font=("Arial", 11)
)

footer.pack(pady=10)

# ====================================
# RUN APP
# ====================================

root.mainloop()