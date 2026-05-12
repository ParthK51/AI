# DFS and BFS using Social Network Example

graph = {}

# ---------- INPUT ----------

n = int(input("Enter number of people: "))

for i in range(n):

    person = input("Enter person name: ")

    friends = input(f"Enter friends of {person} separated by space: ").split()

    graph[person] = friends

# ---------- DFS ----------

visited = set()

def dfs(person):

    if person not in visited:

        print(person, end=" ")

        visited.add(person)

        for friend in graph[person]:
            dfs(friend)

# ---------- BFS ----------

def bfs(start):

    visited_bfs = []
    queue = []

    visited_bfs.append(start)
    queue.append(start)

    while queue:

        person = queue.pop(0)

        print(person, end=" ")

        for friend in graph[person]:

            if friend not in visited_bfs:

                visited_bfs.append(friend)
                queue.append(friend)

# ---------- MAIN ----------

start = input("Enter starting person: ")

print("\nDFS Friend Traversal:")
dfs(start)

print("\n")

print("BFS Friend Traversal:")
bfs(start)