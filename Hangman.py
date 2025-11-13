import random
def han():
    words =["mango","apple","grapes","watermelon","lemon","cherry","kiwi","dragonfruti"]
    word = random.choice(words)
    guessed_letter =[]
    attempts = 6
    word_dis=["_"]*len(word)
    print("Start game of Hangman")
    print("You have 6 wrong attame but not any more")

    while attempts >0:
        print("Words:",' '.join(word_dis))
        print("Guessed letter",' '.join(guessed_letter))
        guess = input("Enter  the letter:").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet at a time and it should in alphabets only ok ")
            continue
            
        if guess in guessed_letter:
            print("You guess is correct congratulations..")
            continue

        guessed_letter.append(guess)

        if guess in word:
            print("Good guess!\n")
            for i in range(len(word)):
                if word[i] == guess:
                    word_dis[i] = guess
            if "_" not in word_dis:
                print("Superb You guess the correct word:",word)
                break
        else:
            attempts -= 1
            print("Wrong guess! attempts guesses left")
    else:
        print("Out of the attemps the word is :",word)


han()