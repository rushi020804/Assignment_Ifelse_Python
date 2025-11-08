
#Vowel or Conconant





alphabet = input("Enter the Alphabet: ")

if ('A' <= alphabet <= 'Z') or ('a' <= alphabet <= 'z'):
    if alphabet in ['A','E','I','O','U','a','e','i','o','u']:
        print("Alphabet is Vowel")
    else:
        print("Alphabet is Consonant")
else:
    print("Enter a Valid Alphabet")

