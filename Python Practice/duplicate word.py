#making a function to remove duplicates for the sentance 
def remove_duplicate(sentance):
    words=sentance.split()
    new_sentance= [ ]

    for word in words:
        if word not in new_sentance:
            new_sentance.append(word)

    return " ".join(new_sentance)

text=input("enter the sentance: ")
print(f"after removing duplicates the sentance is {remove_duplicate(text)}")