# lst=['machine','learning', 'college']
# count=0
# vowels=['a','e','i','o','u','A','E','I','O','U']
# for word in lst:
#     if word in vowels:
#         count+=1
#         print(word,"=",count)


def count_vowels(sentance):
    vowels='aeiouAEIOU'
    words=sentance.split()
    result={ }
    for word in words:
        count=0
        for ch in word:
            if ch in vowels:
                count+=1
        result[word]=count
    return result
    
text=input('enter the sentance: ')
print(count_vowels(text))