print ("Добро пожаловать в программу по расчету сопротивления кабеля! ")


while True:
    try:
        a = float (input("Введите сечение кабеля(мм2)\n"))
        break
    except ValueError:
        print("Ошибка ввода!")


while True:
    try:
        b = float (input("Введите длину кабеля(м)\n"))
        break
    except ValueError:
        print("Ошибка ввода!")   


while True:
    try:
        с = float (input("Введите удельное сопротивление материала проводника\n"))
        break
    except ValueError:
        print("Ошибка ввода!")


Сумма = ((a / b) * с )
print("Сопротивление проводника")


print(f"{Сумма:.4f} Ом") #Вот так округлять эту шляпу
