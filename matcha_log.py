drinks = []

print("🍵 Welcome to the Favorite Matcha & Coffee Log 🍵")

while True:

    print("\n1. Add a Drink")
    print("2. View Drinks")
    print("3. Exit")

    choice = input("\nChoose an option: ")

    # ADD DRINK
    if choice == "1":

        name = input("Enter drink name: ")

        drink_type = input("Enter type (Matcha/Coffee): ")

        rating = input("Enter rating out of 10: ")

        cafe = input("Enter cafe name: ")

        drink = {
            "name": name,
            "type": drink_type,
            "rating": rating,
            "cafe": cafe
        }

        drinks.append(drink)

        print("\n✅ Drink added successfully!")

    # VIEW DRINKS
    elif choice == "2":

        if len(drinks) == 0:
            print("\nNo drinks added yet.")

        else:
            print("\n☕ Your Favorite Drinks:\n")

            for d in drinks:

                print("----------------------")
                print("Drink:", d["name"])
                print("Type:", d["type"])
                print("Rating:", d["rating"])
                print("Cafe:", d["cafe"])

    # EXIT
    elif choice == "3":

        print("\nGoodbye 🍃")
        break

    # INVALID OPTION
    else:
        print("\n❌ Invalid choice. Try again.")