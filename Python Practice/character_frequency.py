def char_freq(text):
    freq={}
    for char in text:
        if char in freq:
            freq[char]+=1
        else:
            freq[char]=1
    return freq

texts=input("Enter the text: ")
print("Frequency of each character in the text: ", char_freq(texts))