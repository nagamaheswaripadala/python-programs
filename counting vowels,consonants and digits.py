s=input("enter a line of text")
vowels=consonants=digits=0      #or yo can give each value as zero separately
for ch in s:
    if ch.lower() in "aeiou":
        vowels+=1
    elif ch.isalpha():
        consonants+=1
    elif ch.isdigit():
        digits+=1
print("vowels:{}\nconsonants:{}\ndigits:{}".format(vowels,consonants,digits))
"""print("vowels=",vowels)
print("consonants=",consonants)
print("digits=",digits)"""
