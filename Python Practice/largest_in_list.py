def largest_in_list(lst):
    new_list=list(sorted(set(lst)))
    print("List: ", new_list)
    return new_list[-1]

list1=[2,5,6,4,7,2,1,4,3,6,8,9,7,6,5,4,3]
print("Largest number in the list: ", largest_in_list(list1))