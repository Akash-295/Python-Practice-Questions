# lst=[1,2,3,4,4,5,3,3,4,3,3,6]
# lst1=[]
# for i in lst:
#     count=0
#     if  i not in lst1:
#         lst1.append(i)
# print(lst1)

lst=[1,2,3,4,4,5,3,3,4,3,3,6]
frequent_num=lst[0]
for num in lst:
    if lst.count(num)>lst.count(frequent_num):
        frequent_num=num
print(frequent_num)