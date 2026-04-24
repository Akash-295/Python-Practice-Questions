def longest_word(sentance):
    words=sentance.split()
    longest=" "

    for word in words:
        if len(word)>len(longest):
            longest = word
    
    return longest 

text=input("enter the text: ")
print(f"Longest word is {longest_word(text)}")