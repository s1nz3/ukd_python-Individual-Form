shopping_list = []

while True:
    print("=="*20)
    print("Menu:")
    print("1. додати")
    print("2. видалити")
    print("3. показати")
    print("4. вийти")
    print("=="*20)

    
    choice = int(input("виберіть (1-4): "))
    print("=="*20)
    
    if choice == 1:
        product = input("введіть назву продукту для додавання: ")
        shopping_list.append(product)
        print("=="*20)
        print(f"{product} додано до списку покупок")
    elif choice == 2:
        product = input("введіть назву продукту для видалення: ")
        if product in shopping_list:
            shopping_list.remove(product)
            print("=="*20)
            print(f"{product} видалено зі списку покупок")
        else:
            print("=="*20)
            print(f"{product} не знайдено у списку покупок")
    elif choice == 3:
        print("=="*20)
        print("список покупок:")
        for item in shopping_list:
            print(f"- {item}")
    elif choice == 4:
        print("=="*20)
        print("до побачення")
        break
    else:
        print("=="*20)
        print("неправильний вибір")