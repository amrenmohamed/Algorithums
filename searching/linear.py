target = 7
arr = [3, 7, 9, 2]

for i, x in enumerate(arr):
    if x == target:
        print("Found at index", i)
        break
else:
    print("Not found")
