def reverse(words):
    reverse=""
    for char in words:
        reverse=char+reverse
    return f"The reverse of {words}: {reverse}"
words=str(input("enter the word: "))
print(reverse(words))