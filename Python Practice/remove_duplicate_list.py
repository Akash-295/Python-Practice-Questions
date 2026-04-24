#removing a duplicates from a list 

def remove_duplicates(input_list):
    return list(set(input_list))

sample_list = [1,2,26,4,3,5,5,2,19,11, 1,26,4,7]
print(f"original List: {sample_list}")
result = remove_duplicates(sample_list)
print(f"list after removing duplicates: {result}")