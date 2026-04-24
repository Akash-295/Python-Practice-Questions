def check_anagram(str1,str2):
    if len(str1)!=len(str2):
        return False
    else:
        freq1={}
        freq2={}
        for char in str1:
            freq1[char]=freq1.get(char,0)+1
            
        for char in str2:
            freq2[char]=freq2.get(char,0)+1
            
        return freq1==freq2
    
text1=input("Enter the first word: ")
text2=input("Enter the second word: ")
print(check_anagram(text1,text2))