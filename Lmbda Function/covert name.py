
#Convert names to uppercase with map().

names=['happy', 'sad', 'arogance', 'wipeout']

upper_name=map(lambda name:name.upper(), names)
print("Names in UpperCase: ", list(upper_name))