score = 50

def game():
    global score
    score += 30

    bonus = 10

    def add_bonus():
        nonlocal bonus
        bonus = 20

    add_bonus()
    print(score)

game()

#this was an output predicting drill