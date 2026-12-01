import random 

number = random.randint(1, 100)

while True:
    guess = int(input("напиши число від 1 до 100: "))
    
    if guess < number:
        print("замалий, спробуй ще раз")
    elif guess > number:
        print("завеликий, спробуй ще раз")
    else:
        print("вітаю, ви вгадали правильне число")
        break