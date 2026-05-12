
# Graph Coloring Problem using Greedy Algorithm

def graph_coloring(V, adj):
    # result[u] stores the color assigned to vertex u
    # -1 means no color is assigned yet
    result = [-1] * V

    # Assign the first color (0) to the first vertex
    result[0] = 0

    # A temporary array to store available colors. 
    # available[cr] = True means color 'cr' is currently used by a neighbor
    available = [False] * V

    # Assign colors to remaining V-1 vertices
    for u in range(1, V):
        
        # Mark colors of all adjacent vertices as unavailable
        for i in adj[u]:
            if result[i] != -1:
                available[result[i]] = True

        # Find the first available color
        color = 0
        while color < V:
            if not available[color]:
                break
            color += 1

        # Assign the found color
        result[u] = color

        # Reset the available array for the next vertex
        for i in adj[u]:
            if result[i] != -1:
                available[result[i]] = False

    # Print the result
    print("\n--- Vertex Color Assignment ---")
    for u in range(V):
        print(f"Vertex {u+1} ---> Color {result[u]}")


# ---------------- MAIN ----------------

# Simple Input: Number of vertices and edges
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

# Initialize adjacency list
adj = [[] for _ in range(V)]

print(f"\nEnter {E} edges (format: u v):")
for i in range(E):
    u, v = map(int, input(f"Edge {i+1}: ").split())
    # Subtract 1 to handle 1-based indexing internally
    adj[u-1].append(v-1)
    adj[v-1].append(u-1)

# Call the coloring function
graph_coloring(V, adj) 