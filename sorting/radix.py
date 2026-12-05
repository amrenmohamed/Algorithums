def radix_sort(arr):
    exp, max_num = 1, max(arr)
    while max_num // exp > 0:
        buckets = [[] for _ in range(10)]
        for num in arr:
            buckets[(num // exp) % 10].append(num)
        arr = [num for bucket in buckets for num in bucket]
        exp *= 10
    return arr

# Example
nums = [170, 45, 75, 90, 802, 24, 2, 66]
print(radix_sort(nums))  # [2, 24, 45, 66, 75, 90, 170, 802]