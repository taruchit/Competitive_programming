def construct_array(N, C, M):
    """
    N: Length of the array
    C: Desired cost of reverse sort
    Construct array with elements from M to N.
    """
    if N == 1:
        return str(M)
    
    # Check if the remaining cost fits comfortably within the bounds of a sequential build
    if (C - 1) >= (N - 2) and (C - 1) <= (N * (N - 1) // 2 - 1):
        return str(M) + " " + construct_array(N - 1, C - 1, M + 1)
    else:
        # FIX: Changed / 2 to // 2 to avoid float types in delta
        delta = int(C - (N * (N - 1) // 2) + 1)
        y = construct_array(N - 1, C - delta, M + 1)
        smallarr = y.split(" ")
        newarr = [str(M)]
        newarr.extend(smallarr)
        
        # Reverse the sub-array based on delta
        ans = " ".join(map(str, newarr[:delta][::-1] + newarr[delta:]))
        return ans

T=int(input())

for _ in range(T):
    # Each test case consists of 1 lines
    # Each line contains two integers N and C, the length of array and desired cost of reverse sort respectively
    N, C=map(int, input().split(" "))
    if C< N-1 or C> (N*(N+1))//2 - 1:
        print("Case #{}: IMPOSSIBLE".format(_+1))
    else:
        arr=construct_array(N, C, 1)
        # Output the constructed array for the test case
        print("Case #{}: {}".format(_ + 1, arr))