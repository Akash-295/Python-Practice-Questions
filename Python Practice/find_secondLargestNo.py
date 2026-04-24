# program to find second largest number in a list 
def find_second_largest(numbers):
    
    first, second = float('-inf'), float('-inf')
    
    for num in numbers:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    return second

sample_list = [12, 35, 1, 10, 34, 1, 35, 67, 89,]

second_largest = find_second_largest(sample_list)
print(f"The second largest number in the list is: {second_largest}")