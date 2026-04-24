def flate_list(lst):
    flate=[]
    for sublist in lst:
        for item in sublist:
            flate.append(item)
            
    return flate
        
List=[[1,2,3],[4,5],[6,7,8,9]]
print("Flatten List: ", flate_list(List))

# List=[[1,2,3],[4,5,6],[7,8]]
# flate_lst=[]

# for sublist in List:
#     for item in sublist:
#         flate_lst.append(item)
        
# print(flate_lst)