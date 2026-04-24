#Function to find common elements in two lists 
def common_elements(list1, list2):
    common =[ ]
    for element in list1:
        if element in list2 and element not in common:
            common.append(element)
    return common 

lst1=[1,2,3,4,5,7,8]
lst2=[5,6,2,8,1,11]

result = common_elements(lst1, lst2)
print(f"common elements in the two lists are: {result}")

