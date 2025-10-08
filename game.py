import random as rm

def game():
    print("you are playing the game...")
    score = rm.randint(1, 65)

    with open('hiscore.txt') as f:
        hiscore = f.read()
        print(hiscore)        
        if hiscore != "":
            hiscore = int(hiscore)
        else:
            hiscore = 0
        print(f"your hiscore {score}")

        if (score>hiscore or score <= hiscore):
            with open("hiscore.txt", "w") as f:
                f.write(str(score))

game()