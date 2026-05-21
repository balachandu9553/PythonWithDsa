def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])   # first window
    max_sum = window_sum
    print(f"First window Sum:{max_sum}")
    for i in range(k, len(arr)):
        print(arr[i])
        print(arr[i-k])
        window_sum = window_sum + arr[i] - arr[i - k]  # slide window
        max_sum = max(max_sum, window_sum)
        print(f"Window Sum:{window_sum}")
        print(f"Max Sum:{max_sum}")
        print("=================================================================")

    return max_sum
arr = [2, 1, 5, 1, 3, 2]
k = 3

print("Max sum:", max_sum_subarray(arr, k))