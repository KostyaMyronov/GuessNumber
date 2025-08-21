import random

while True:
    ch = random.randint(1, 100)
    user = int(input('Ввгадайте число від 1 до 100: '))
    while user < ch or user > ch:
        if user > ch:
            print('Введене число більше ніж загадане!')
        else:
            print('Введене число меньше ніж загадане!')
        user = int(input('Ввгадайте число від 1 до 100: '))
    print('Ви вгадали задане число!')