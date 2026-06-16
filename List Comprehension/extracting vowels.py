
#Extracting vowels from the string

str='learning'
vowels = 'aeiouAEIOU'

ext_vowel=[ch for ch in str if ch in vowels]
print(ext_vowel)