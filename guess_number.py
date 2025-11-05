from random import randint

randm = randint(1,100)
print('Угадайте число от 1 до 100')

while True:
    choice = int(input('Введите число: '))
    if choice < randm:
        print("Ваше число меньше того, что загадано")
    elif choice > randm:
        print("Ваше число больше того, что загадано")
    elif choice == randm: 
        break
print("Отличная интуиция! Вы угадали число :)")
        
        