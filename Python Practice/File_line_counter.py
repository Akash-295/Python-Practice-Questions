#Program to count the number of lines, words, and characters in a text file
file_name =input("Enter the file name: ")

try:
    with open(file_name, 'r') as f:
        content = f.readlines()
        
        
    line_count = len(content)
    
    word_count = sum(len(line.split()) for line in content)
    
    char_count = sum (len(line) for line in content)
    
    print(f"Number of lines: {line_count}")
    print(f"Number of words: {word_count}")
    print(f"Number of characters: {char_count}")
    
except FileNotFoundError:
    print("File not found!")

# line_count = 0
# word_count = 0 
# char_count = 0


# with open('sample.txt', 'r') as f:
#     for line in f:
#         line_count += 1
#         word_count += len(line.split())
#         char_count += len(line)
        
# print(f"number of lines: {line_count}")
# print(f"number of words: {word_count}")
# print(f"number of characters: {char_count}")

