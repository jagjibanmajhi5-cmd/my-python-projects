import random

number = random.randint(1, 10)
print("1 ru 10 bhitare gote number guess kara!")

while True:
    guess = int(input("Tuma guess: "))
    if guess == number:
        print("Wah! Thik heigala! 🎉")
        break
    elif guess < number:
        print("Aau bada number try kara")
    else:
        print("Aau sana number try kara")
