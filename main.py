# main.py

from graph import graph
from algorithms import bfs, dfs, dijkstra
from ui import (
    show_map, show_header, show_footer,
    print_bfs, print_dfs, print_dijkstra
)
from utils import get_user_input, validate_node


def main():
    show_header()
    show_map()

    start, end = get_user_input(graph)

    if not validate_node(graph, start) or not validate_node(graph, end):
        print("❌ Invalid room selected!")
        return

    # 🟢 BFS
    bfs_path = bfs(graph, start, end)

    # 🟡 DFS
    dfs_order = dfs(graph, start)

    # 🔵 Dijkstra
    dijkstra_path, cost = dijkstra(graph, start, end)

    # OUTPUT SECTION
    print_bfs(bfs_path)
    print_dfs(dfs_order)
    print_dijkstra(dijkstra_path, cost)

    show_footer()


if __name__ == "__main__":
    main()
    