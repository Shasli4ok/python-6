secret_word = input("введите слово: ")
print("\033[2J")
win = False
all_letters = []
true_letters = []
points = [0,0,0] 
counter = 0
while not win:
    letter = input(f"\nигрок {counter + 1} введите букву: ")
    if letter in all_letters:
        print("эта буква уже вводилась")
    elif letter in secret_word:
        print("вы угадали букву")
        points[counter]+=1
        print(f"игрок {counter+1} ваши очки {points[counter]}")
        true_letters.append(letter)
    else:
        print("такой буквы нет в слове") 
        counter +=1
        if counter == 3:
            counter=0
    all_letters.append(letter)
    win=True
    for symbol in secret_word:
        if symbol in true_letters:
            print(symbol, end="")
        else:
            print("*", end="")
            win=False
print(f"""
очки игроков:
    1 игрок - {points[0]}
    2 игрок - {points[1]}
    3 игрок - {points[2]}
 """)