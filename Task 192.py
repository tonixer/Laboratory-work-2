a1 = int(input("Введіть перший стовпчик: "))
b1 = int(input("Введіть перший рядок "))
a2 = int(input("Введіть другий стовпчик: "))
b2 = int(input("Введіть другий рядок: "))
a = a2 - a1
b = b2 - b1
if a == b or a == -b:
    print("yes")
else:
    print("no")
        