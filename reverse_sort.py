def reverse_sort(arr, N):
    cost=0
    for i in range(N-1):
        # Find the index of the minimum element in the unsorted part of the array
        min_index=i
        for j in range(i+1, N):
            if arr[j]<arr[min_index]:
                min_index=j
        # Swap the minimum element with the first element of the unsorted part of the array
        arr[i], arr[min_index]=arr[min_index], arr[i]
        # Update the cost by adding the length of the reversed subarray
        cost+=(min_index-i+1)
    return cost

T=int(input())
costs=[]
for _ in range(T):
    # Each test case consists of two lines
    # First line contains an integer N, the size of the array
    N=int(input())
    # Second line contains N space-separated integers, the elements of the array
    arr=list(map(int, input().split()))
    cost=0
    cost=reverse_sort(arr, N)
    costs.append(cost)

# Output the cost for each test case
for cost in costs:
    print("Case #{}: {}".format(costs.index(cost)+1, cost))
    