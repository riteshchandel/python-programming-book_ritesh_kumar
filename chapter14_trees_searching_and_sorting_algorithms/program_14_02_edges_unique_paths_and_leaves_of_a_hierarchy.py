# parent of every member of a team (None for the root)
parent = {"Director": None, "HOD-CSE": "Director",
          "HOD-ECE": "Director", "Asha": "HOD-CSE", "Ravi": "HOD-CSE",
          "Meera": "HOD-ECE", "Kabir": "Ravi"}

nodes = len(parent)
edges = sum(1 for p in parent.values() if p is not None)
print("nodes:", nodes, "| edges:", edges, "| n - 1 =", nodes - 1)

def path_to_root(person):
    path = [person]
    while parent[path[-1]] is not None:          # exactly one way up
        path.append(parent[path[-1]])
    return path

print(" -> ".join(path_to_root("Kabir")))
children = {p: [c for c, q in parent.items() if q == p]
            for p in parent}
leaves = [p for p, c in children.items() if not c]
print("leaves:", leaves)
