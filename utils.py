# utils.py

def validate_node(graph, node):
    return node in graph


def get_user_input(graph):
    print("\nAvailable Rooms:")
    for node in graph:
        print(" -", node)

    start = input("\nEnter START room: ")
    end = input("Enter DESTINATION room: ")

    return start, end