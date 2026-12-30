def count_vowel(text): 
    text=text.lower()
    count=0
    for char in text:
        if char in "aeiou":
            count+=1

    return f"{count}"

text=str(input("enter the word: "))
print(count_vowel(text))