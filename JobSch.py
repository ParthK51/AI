# Job Scheduling with Deadlines (Greedy Algorithm)

n = int(input("Enter number of jobs: "))
jobs = []

for i in range(n):
    name = input("Enter job name: ")
    deadline = int(input("Enter deadline: "))
    profit = int(input("Enter profit: "))
    jobs.append((profit, deadline, name))

# Sort jobs by profit in descending order
jobs.sort(reverse=True)

# Find max deadline33
max_deadline = 0
for j in jobs:
    if j[1] > max_deadline:
        max_deadline = j[1]

# Initialize slots (1 to max_deadline)
slots = [None] * (max_deadline + 1)
total_profit = 0

for profit, deadline, name in jobs:
    # Try to find an available slot backwards from the deadline
    for i in range(deadline, 0, -1):
        if slots[i] is None:
            slots[i] = name
            total_profit += profit
            break

print("\nScheduled Jobs:", [job for job in slots if job is not None])
print("Total Profit:", total_profit)
