#making a function that separate the even and odd number from the list 
def even_odd_separation(lst):
    even_no=[]
    odd_no=[]
    for i in lst:
        if i%2==0:
            even_no.append(i)
        else:
            odd_no.append(i)
    return f"even number: {even_no} \nodd number: {odd_no}"

list1=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
print(even_odd_separation(list1))