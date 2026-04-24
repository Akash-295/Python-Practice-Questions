def vowel_count(word):
    vowels=['a','e','i','o','u','A','E','I','O','U']
    count=0
    for char in word:
        if char in vowels:
            count+=1
    return count
    
words=input("Enter the Word: ")
print(f"Number of vowels in the word {words} are {vowel_count(words)}")