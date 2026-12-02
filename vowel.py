vowel={'a','e','i','o','u','A','E','I','O','U'}
a=input()
if a in vowel:
    print( f"The Character {a} is Vowel")
elif a>='A' and a<='z':
    print(f"The Character {a} is Consonant")
else:
    print("Invalid Input")
