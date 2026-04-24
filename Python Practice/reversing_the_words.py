def reversing_the_words(sentance):
    words=sentance.split()
    reversed_words=words[::-1]
    joined_words=" ".join(reversed_words)
    return joined_words

para= input("Enter the sentence: ")
print("reversed sentence: ", reversing_the_words(para))