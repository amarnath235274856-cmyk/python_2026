# SUPER MARKET BILL GENERATION SYSTEM

products = {}
cart = {}
total_sales = 0

while True:

    print("\n======= SUPER MARKET SYSTEM =======")
    print("1. Add Product")
    print("2. Search Product")
    print("3. View Products")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Check Stock")
    print("7. Add to Cart")
    print("8. Remove from Cart")
    print("9. View Cart")
    print("10. Generate Bill")
    print("11. Sales Report")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    # ADD PRODUCT
    if choice == 1:
        product = input("Enter product name: ").lower()
        price = float(input("Enter price: "))
        stock = int(input("Enter stock: "))

        products[product] = [price, stock]

        print("Product added successfully!")

    # SEARCH PRODUCT
    elif choice == 2:
        product = input("Enter product name: ").lower()

        if product in products:
            print("Price:", products[product][0])
            print("Stock:", products[product][1])
        else:
            print("Product not found!")

    # VIEW PRODUCTS
    elif choice == 3:
        for product, details in products.items():
            print(product, "Price:", details[0],
                  "Stock:", details[1])

    # UPDATE PRODUCT
    elif choice == 4:
        product = input("Enter product name: ").lower()

        if product in products:
            products[product][0] = float(input("Enter new price: "))
            products[product][1] = int(input("Enter new stock: "))
            print("Product updated!")
        else:
            print("Product not found!")

    # DELETE PRODUCT
    elif choice == 5:
        product = input("Enter product name: ").lower()

        if product in products:
            del products[product]
            print("Product deleted!")
        else:
            print("Product not found!")

    # CHECK STOCK
    elif choice == 6:
        product = input("Enter product name: ").lower()

        if product in products:
            print("Available Stock:", products[product][1])
        else:
            print("Product not found!")

    # ADD TO CART
    elif choice == 7:
        product = input("Enter product name: ").lower()

        if product in products:
            quantity = int(input("Enter quantity: "))

            if quantity > 0 and quantity <= products[product][1]:
                cart[product] = cart.get(product, 0) + quantity
                products[product][1] -= quantity
                print("Product added to cart!")
            else:
                print("Insufficient stock or invalid quantity!")
        else:
            print("Product not found!")

    # REMOVE FROM CART
    elif choice == 8:
        product = input("Enter product name: ").lower()

        if product in cart:
            quantity = int(input("Enter quantity to remove: "))

            if 0 < quantity <= cart[product]:
                cart[product] -= quantity
                products[product][1] += quantity

                if cart[product] == 0:
                    del cart[product]

                print("Product removed from cart!")
            else:
                print("Invalid quantity!")
        else:
            print("Product not in cart!")

    # VIEW CART
    elif choice == 9:
        if cart:
            for product, quantity in cart.items():
                price = products[product][0]
                print(product, quantity, price,
                      "Total:", quantity * price)
        else:
            print("Cart is empty!")

    # GENERATE BILL
    elif choice == 10:
        if cart:
            print("\n========== SUPER MARKET BILL ==========")

            subtotal = 0

            for product, quantity in cart.items():
                price = products[product][0]
                amount = price * quantity
                subtotal += amount

                print(product, quantity, price, amount)

            discount = 0

            if subtotal >= 1000:
                discount = subtotal * 0.10

            taxable_amount = subtotal - discount
            gst = taxable_amount * 0.05
            grand_total = taxable_amount + gst

            print("---------------------------------------")
            print("Subtotal:", subtotal)
            print("Discount:", discount)
            print("GST (5%):", gst)
            print("Grand Total:", grand_total)

            payment = input("Payment Mode (Cash/UPI/Card): ")

            print("Payment Mode:", payment)
            print("Payment Status: PAID")
            print("Thank you for shopping!")

            total_sales += grand_total
            cart.clear()

        else:
            print("Cart is empty!")

    # SALES REPORT
    elif choice == 11:
        print("Total Sales:", total_sales)

    # EXIT
    elif choice == 12:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
