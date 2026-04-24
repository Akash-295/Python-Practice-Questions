
# arr = [2, 4, 6, 3, 10]
# print(count_greater_than_previous_average(arr)) 

# def count_greater_than_previous_average(arr):
#     if len(arr) <= 1:
#         return 0

#     count = 0
#     total = arr[0]  # sum of previous elements

#     for i in range(1, len(arr)):
#         avg = total / i
#         if arr[i] > avg:
#             count += 1
#         total += arr[i]

#     return count
def count_greater_than_previous_average(arr):
    # If array has 0 or 1 element, no comparison is possible
    if len(arr) <= 1:
        return 0

    count = 0
    total = arr[0]  # sum of previous elements

    # Start from second element
    for i in range(1, len(arr)):
        average = total / i
        if arr[i] > average:
            count += 1
        total += arr[i]

    return count


# -------- Main Program --------
n = int(input("Enter number of elements: "))

arr = []
print("Enter the elements:")
for i in range(n):
    arr.append(int(input()))

result = count_greater_than_previous_average(arr)

print("Number of elements greater than the average of previous elements:", result)


