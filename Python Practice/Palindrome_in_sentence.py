#function for finding a palindrom word in sentance
def is_palindrom(sentence):
    words=sentence.split()
    lst=[]
    for word in words:
        if word==word[::-1]:
            lst.append(word)
    return lst

para="madam is playing racecar"
print("Palindrom: ",is_palindrom(para))