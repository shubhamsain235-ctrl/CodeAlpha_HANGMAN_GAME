import random
words=["python",
       "programmming",
       "computer",
       "engineer",
       "science",
       "mathematics",
       "devloper",
       "devlopment",
       "docker",
       "javascript"]

secret_word=random.choice(words)

gussed_letter=[]
attempts=6

print("============================================================")
print("        WELCOME SHUBHAM TO YOUR FIRST GAME HANGMAN")
print("============================================================")

while attempts>0:
    display_words=""
    for letter in secret_word:

        if letter in gussed_letter:

            display_words+=letter+""
        else:
            display_words+="_"

    print("\nword:",display_words)

    print("remaining attempts",attempts)

    if all(letter in gussed_letter for letter in secret_word):

        print("congratulations you won!!")
        break

    guess=input("guess a letter:").lower()

    if len(guess)!=1 or not guess.isalpha():

        print("please enter a single alphabet")
        continue

    if guess in gussed_letter:
        print("sir you already choosed this alphabet please choose another one")
        continue

    gussed_letter.append(guess)

    if guess in secret_word:

        print("correct guess!")
    else:
        attempts-=1

        print("incorrect guess")

else:
    print("game over!")

    print("Thanks for play")

    print("the correct word was",secret_word)