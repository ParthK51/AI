INF = 999999

# Input vertices and edges
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

# Create graph matrix
graph = [[0 for _ in range(V)] for _ in range(V)]

print("Enter edges and weights (Format: v1 v2 weight):")

# Input edges
for i in range(E):
    u, v, w = map(int, input(f"Enter Edge {i+1}: ").split())
    # Subtract 1 to convert 1-based input to 0-based indexing
    graph[u-1][v-1] = w
    graph[v-1][u-1] = w

selected = [False] * V
selected[0] = True

edge_count = 0

print("\nEdge : Weight")

while edge_count < V - 1:

    minimum = INF
    x = 0
    y = 0

    for i in range(V):

        if selected[i]:

            for j in range(V):

                if not selected[j] and graph[i][j]:

                    if minimum > graph[i][j]:
                        minimum = graph[i][j]
                        x = i
                        y = j

    print(f"{x+1} - {y+1} : {graph[x][y]}")

    selected[y] = True
    edge_count += 1