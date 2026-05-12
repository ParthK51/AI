# Selection Sort using Greedy Algorithm

arr = list(map(int, input("Enter elements: ").split()))

n = len(arr)

for i in range(n):

    # Assume current element is minimum
    min_index = i

    # Find actual minimum element
    for j in range(i + 1, n):

        if arr[j] < arr[min_index]:
            min_index = j

    # Swap elements
    arr[i], arr[min_index] = arr[min_index], arr[i]

print("\nSorted Array:")

for num in arr:
    print(num, end=" ")