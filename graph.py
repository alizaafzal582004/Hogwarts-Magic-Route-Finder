# graph.py

graph = {
    "Library": {"Hallway": 2, "Classroom": 4},
    "Hallway": {"Library": 2, "Dungeon": 5, "Tower": 3, "Great Hall": 2},
    "Dungeon": {"Hallway": 5, "Great Hall": 2},
    "Tower": {"Hallway": 3},
    "Great Hall": {"Hallway": 2, "Dungeon": 2, "Classroom": 3},
    "Classroom": {"Library": 4, "Great Hall": 3}
}