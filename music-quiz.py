play_again = "yes"

while play_again == "yes":
    score = 0

    print("🎵 Welcome to the Music Quiz!")
    print("Answer each question by typing A, B, C, or D.\n")

    # Question 1
    print("1) Who is the lead singer of Queen?")
    print("A) Axl Rose")
    print("B) Freddie Mercury")
    print("C) Steven Tyler")
    print("D) Mick Jagger")

    q1 = input("Your answer: ").lower()

    if q1 == "b":
        print("Correct!\n")
        score += 1
    else:
        print("Incorrect. The correct answer is B) Freddie Mercury.\n")

    # Question 2
    print("2) Who was the drummer of NIrvna?")
    print("A) Lars Ulrich")
    print("B) Taylor Hawkins")
    print("C) Dave Grohl")
    print("D) Roger Taylor")

    q2 = input("Your answer: ").lower()

    if q2 == "c":
        print ("Correct!\n")
        score += 1
    else:
        print("Incorrect. The correct answer is C) Dave Grohl.\n")

    # Question 3
    print("3) Which band made the song Don't Stop Believing?")
    print("A) Dave Grohl")
    print("B) Journey")
    print("C) Bon Jovi")
    print("D) Queen")

    q3 = input("Your answer: ").lower()

    if q3 == "b":
        print("Correct!\n")
        score += 1
    elif q3 == "a":
        print("There is no way you put that")
    else:
        print("Incorrect. The correct answer is B) Journey.\n")

    # Question 4
    print("4) What instrument does Slash play?")
    print("A) Drums")
    print("B) Bass")
    print("C) Piano")
    print("D) Guitar")

    q4 = input("Your answer: ").lower()

    if q4 == "d":
          print("Correct!\n")
          score += 1
    else:
        print("Incorrect. The correct answer is D) Guitar.\n")

    # Final Question
    print("Final Question: Who was the first drummer for Foo Fighters?")
    print("A) Taylor Hawkins")
    print("B) William Goldsmith")
    print("C) Josh Freese")
    print("D) Dave Grohl")

    q_final = input("Your answer: ").lower()

    if q_final == "d":
        print("Correct! Dave Grohl recorded all the drums on the first album.\n")
        score += 1
    elif q_final == "a":
        print("Taylor Hawkins was their longtime drummer, but not the first.\n")
    else:
        print("Incorrect. The correct answer is D) Dave Grohl.\n")


    print("Your final score is:", score)

    play_again = input("Do you want to play again? (yes/no): ").lower()

print("Thanks for playing!")
