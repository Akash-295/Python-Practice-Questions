

def is_palindrom(word):
    if (word==word[::-1]):
        return True
    else:
        return False
    
text=input("Enter a String: ")

if is_palindrom(text):
    print("It is palindrom")
else:
    print("It is not palindrom")

