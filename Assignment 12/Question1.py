#Check whether a character is Vowel or Consonant

def ChkVowel(Alpha):
    if Alpha in "aeiouAEIOU":
        print("Vowel")

    else:

        print("Consonant")

def main():
    Alpha = input("Enter a Alphabet: ")
    ChkVowel(Alpha)

if __name__ == "__main__":
    main()
