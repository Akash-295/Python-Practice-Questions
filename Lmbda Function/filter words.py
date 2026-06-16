
#Filter words longer than 5 characters

words=['anshika', 'akash','ravi', 'rajeshvari', 'aman']

filtered=filter(lambda word: len(word)>5, words)
print("Words Greater than 5 characters: ", list(filtered))

