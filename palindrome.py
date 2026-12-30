def palindrome(text):
    temp=text
    reverse=temp[::-1]
    if text==reverse:
        return f"{text} is an palindrome"
    else:
        return f"{text} isnot an palindrome"
    
text=input("enter the text: ")
print(palindrome(text))
