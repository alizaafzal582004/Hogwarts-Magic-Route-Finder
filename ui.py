# ui.py
from colorama import Fore, Style

def show_map():
    print("\n🏰✨ HOGWARTS MAGICAL MAP ✨🏰\n")

    print("🏰 Tower ─── 🚪 Hallway ─── 📚 Library")
    print("   │              │")
    print("   │              ├── 🎓 Classroom")
    print("   │              │")
    print("🕯️ Dungeon ─── 🍽️ Great Hall\n")


def print_bfs(path):
    print(Fore.GREEN + "\n🟢 BFS SHORTEST PATH (UNWEIGHTED):" + Style.RESET_ALL)
    print(" → ".join(path))


def print_dfs(order):
    print(Fore.YELLOW + "\n🟡 DFS FULL TRAVERSAL:" + Style.RESET_ALL)
    print(" → ".join(order))


def print_dijkstra(path, cost):
    print(Fore.BLUE + "\n🔵 DIJKSTRA SHORTEST PATH (WEIGHTED):" + Style.RESET_ALL)
    print(" → ".join(path))
    print(f"⚡ Total Magical Cost: {cost} Units")


def show_header():
    print("\n✨✨✨ HOGWARTS MAGIC ROUTE SYSTEM ✨✨✨\n")


def show_footer():
    print("\n📜 SPELL COMPLEXITY GRIMOIRE 📜")
    print("BFS → O(V + E)")
    print("DFS → O(V + E)")
    print("Dijkstra → O((V + E) log V)\n")