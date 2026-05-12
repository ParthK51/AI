# DFS and BFS using Social Network Example

graph = {}

# ---------- INPUT ----------

n = int(input("Enter number of people: "))

people = []
for i in range(n):
    name = input(f"Enter name of person {i+1}: ")
    people.append(name)
    graph[name] = []

print("\n--- Define Connections ---")
for i in range(n):
    for j in range(i + 1, n):
        ans = input(f"Is {people[i]} connected with {people[j]}? (y/n): ")
        if ans.lower() == 'y':
            graph[people[i]].append(people[j])
            graph[people[j]].append(people[i])
 
print("\n--- Adjacency List (Social Network) ---")
for person, friends in graph.items():
    print(f"{person}: {', '.join(friends) if friends else 'No friends'}")

# ---------- DFS ----------
def dfs(person, visited):
    if person not in visited:
        print(person, end=" ")
        visited.add(person)
        for friend in graph.get(person, []):
            dfs(friend, visited)

# ---------- BFS ----------

def bfs(start):

    visited_bfs = []
    queue = []

    visited_bfs.append(start)
    queue.append(start)


    while queue:

        person = queue.pop(0)

        print(person, end=" ")

        for friend in graph.get(person, []):

            if friend not in visited_bfs:

                visited_bfs.append(friend)
                queue.append(friend)

# ---------- MAIN ----------

start = input("Enter starting person: ")

print("\nDFS Friend Traversal:")
visited_dfs = set()
dfs(start, visited_dfs)
print("\n")

print("BFS Friend Traversal:")
bfs(start)
print("\n")
