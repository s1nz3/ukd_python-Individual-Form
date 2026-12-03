shopping_list = []

def add_item(item, price):
    print("=" * 50)
    print(f"товар додано:\n{item}: {price} грн")
    print("=" * 50)
    shopping_list.append((item, price))

def total_price():
    print("=" * 50)
    print("загальна вартість:")
    total = 0
    for item, price in shopping_list:
        total += price
    print(f"{total} грн")
    print("=" * 50)
    return total

def show_items():
    print("=" * 50)
    print("список товарів:")
    if not shopping_list:
        print("порожній")
        print("=" * 50)
    else:
        for item, price in shopping_list:
            print(f"- {item}: {price} грн")
            print("=" * 50)
    

while True:
    print("виберіть дію:")
    print("1. додати товар")    # add_item(item, price)
    print("2. показати список товарів") # show_items()
    print("3. показати загальну вартість")  # total_price()
    print("4. вийти")   #break

    choice = int(input("введіть номер дії: "))

    
    if choice == 1:
        try: 
            item = input("введіть назву товару: ")
            price = float(input("введіть ціну товару: "))       
            add_item(item, price)
        except ValueError:
            print("=" * 50)
            print("помилка: введіть коректну ціну (число)")
            print("=" * 50)

    elif choice == 2:
        show_items()

    elif choice == 3:
        total_price()

    elif choice == 4:
        print("=" * 50)
        print("до побачення")
        print("=" * 50)
        break
    
    else:
        print("вибери правильний вибір (1-4)")
        print("=" * 50)
