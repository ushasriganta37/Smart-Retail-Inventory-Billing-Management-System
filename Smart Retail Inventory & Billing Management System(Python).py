fruits = ["apple", "banana", "grapes", "avacado", "kiwi", "sapota", "orange", "papaya", "muskmelon", "mango"]
quantity = [160,120,30,60,60,40,50,72,40,100]
cost_price = [120,25,90,220,80,110,75,60,95,85]
selling_price = [180,40,120,300,100,150,110,80,120,120]
cart_fruit = []
user_quant = []
c_cost = []
cost = []
while True:
    print("======> Login Info <======")
    print("1. Customer")
    print("2. Shopkeeper")
    print("3. Exit")
    sh_cu = input("Choose one option: ")
    if not sh_cu.isdigit():
        print("Invalid input")
        continue
    sh_cu = int(sh_cu)

    # CUSTOMER PANEL
    if sh_cu == 1:
        name = input("Enter your name: ")

        while True:
            mobile_no = input("Enter your mobile number: ")
            if mobile_no.isdigit() and len(mobile_no) == 10 and mobile_no[0] in "6789":
                mobile_no = int(mobile_no)
                break
            else:
                print("Invalid mobile number")

        while True:
            print("========> CUSTOMER PANEL <========")
            print("1. Add Items to cart")
            print("2. Remove Items from cart")
            print("3. View cart")
            print("4. Display menu")
            print("5. Exit")

            user = input("Choose option: ")
            if not user.isdigit():
                print("Invalid input")
                continue

            user = int(user)
            if user == 1:
                frt = input("Which fruit do you want: ").lower()

                if frt in fruits:
                    ind = fruits.index(frt)
                    if frt in cart_fruit:
                        cart_ind = cart_fruit.index(frt)
                        print(f"{frt} is already in your cart")
                        print("1.Yes\n2.No")
                        op = input("Do you want to add more? ")
                        if op.isdigit() and int(op) == 1:
                            quant = int(input("Enter quantity to add: "))
                            if quant > 0 and quantity[ind] >= quant:
                                quantity[ind] -= quant
                                user_quant[cart_ind] += quant
                                cost[cart_ind] += quant * selling_price[ind]
                                c_cost[cart_ind] += quant * cost_price[ind]
                                if quantity[ind] == 0:
                                    fruits.pop(ind)
                                    quantity.pop(ind)
                                    cost_price.pop(ind)
                                    selling_price.pop(ind)
                            else:
                                print("Only", quantity[ind], "kgs available")

                    else: 
                        quant = int(input("How much quantity do you want to add: "))
                        if quant > 0 and quantity[ind] >= quant:
                            quantity[ind] -= quant
                            cart_fruit.append(frt)
                            user_quant.append(quant)
                            cost.append(quant * selling_price[ind])
                            c_cost.append(quant * cost_price[ind])

                            if quantity[ind] == 0:
                                fruits.pop(ind)
                                quantity.pop(ind)
                                cost_price.pop(ind)
                                selling_price.pop(ind)
                        else:
                            print("Only", quantity[ind], "kgs available")
                else:
                    print("Out of stock")

            # ---------------- REMOVE ITEMS ----------------
            elif user == 2:
                frt = input("Which fruit do you want to remove: ").lower()
                if frt in cart_fruit:
                    ind = cart_fruit.index(frt)
                    quant = int(input("How much quantity do you want to remove: "))
                    if quant > 0 and user_quant[ind] >= quant:
                        fruit_name = cart_fruit[ind]
                        if fruit_name in fruits:
                            f_ind = fruits.index(fruit_name)
                            quantity[f_ind] += quant
                        else:
                            fruits.append(fruit_name)
                            quantity.append(quant)
                            cost_price.append(c_cost[ind] // user_quant[ind])
                            selling_price.append(cost[ind] // user_quant[ind])
                        user_quant[ind] -= quant
                        cost[ind] -= quant * (cost[ind] // (user_quant[ind] + quant))
                        c_cost[ind] -= quant * (c_cost[ind] // (user_quant[ind] + quant))
                        if user_quant[ind] == 0:
                            cart_fruit.pop(ind)
                            user_quant.pop(ind)
                            cost.pop(ind)
                            c_cost.pop(ind)
                    else:
                        print("Invalid quantity")
                else:
                    print(frt, "not in your cart")
            elif user == 3:
                print("=====> CART ITEMS <=====")
                for i in range(len(cart_fruit)):
                    print(cart_fruit[i], user_quant[i], "kgs  Rs.", cost[i])
            elif user == 4:
                print("------- MENU -------")
                for i in range(len(fruits)):
                    print(fruits[i], "-", quantity[i], "kg")
                print("---------------------")
            elif user == 5:
                print("----- BILL -----")
                print("Name:", name)
                print("Mobile:", mobile_no)
                print("Total Amount:", sum(cost))
                print("Thank you for shopping!")
                break

            else:
                print("Invalid option")

    # SHOPKEEPER PANEL
    elif sh_cu == 2:
        while True:
            print("======== SHOPKEEPER PANEL ========")
            print("1. Add items to stock")
            print("2. Remove items from stock")
            print("3. Modify cost")
            print("4. View stock")
            print("5. Check item")
            print("6. Profit")
            print("7. Exit")
            op = input("Enter option: ")
            if not op.isdigit():
                print("Invalid option")
                continue
            op = int(op)
            if op == 1:
                frt = input("Fruit name: ").lower()
                if frt not in fruits:
                    quant = int(input("Quantity to add: "))
                    cp = int(input("Cost price per kg: "))
                    sp = int(input("Selling price per kg: "))
                    if quant > 0 and cp > 0 and sp > 0:
                        fruits.append(frt)
                        quantity.append(quant)
                        cost_price.append(cp)
                        selling_price.append(sp)
                else:
                    print(frt, "is already in stock")
                    print("1.Yes\n2.No")
                    choice = input("Add more quantity? ")

                    if choice.isdigit() and int(choice) == 1:
                        ind = fruits.index(frt)
                        quant = int(input("How much quantity to add: "))
                        if quant > 0:
                            quantity[ind] += quant
            elif op == 2:
                frt = input("Remove fruit: ").lower()
                if frt in fruits:
                    ind = fruits.index(frt)
                    quant = int(input("Quantity to remove: "))
                    if quant > 0 and quantity[ind] >= quant:
                        quantity[ind] -= quant

                        if quantity[ind] == 0:
                            fruits.pop(ind)
                            quantity.pop(ind)
                            cost_price.pop(ind)
                            selling_price.pop(ind)
                else:
                    print("Not in stock")
            elif op == 3:
                frt = input("Fruit name: ").lower()
                if frt in fruits:
                    ind = fruits.index(frt)
                    print("1. Increase\n2. Decrease")
                    ch = int(input("Choose option: "))

                    print("1. Cost Price\n2. Selling Price")
                    x = int(input("Choose option: "))

                    amt = int(input("Amount: "))

                    if ch == 1 and x == 1:
                        cost_price[ind] += amt
                    elif ch == 1 and x == 2:
                        selling_price[ind] += amt
                    elif ch == 2 and x == 1 and cost_price[ind] >= amt:
                        cost_price[ind] -= amt
                    elif ch == 2 and x == 2 and selling_price[ind] >= amt:
                        selling_price[ind] -= amt
                    else:
                        print("Invalid option")
            elif op == 4:
                for i in range(len(fruits)):
                    print(fruits[i], quantity[i], "kg", " SP:", selling_price[i], " CP:", cost_price[i])
            elif op == 5:
                frt = input("Fruit name: ").lower()
                print("Available" if frt in fruits else "Not available")
            elif op == 6:
                if sum(c_cost) == 0:
                    print("No profit yet")
                else:
                    profit = sum(cost) - sum(c_cost)
                    percent = (profit * 100) / sum(c_cost)
                    print("Profit:", profit)
                    print("Profit %:", percent)
            elif op == 7:
                break

            else:
                print("Invalid option")

    elif sh_cu == 3:
        print("Thank you!")
        break

    else:
        print("Invalid input")
