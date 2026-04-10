import requests

BASE_URL = "http://127.0.0.1:5000"

def menu():
    while True:
        print("\n==== Inventory CLI ====")
        print("1. View Inventory")
        print("2. Add Item")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. Fetch Product from API")
        print("6. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                res = requests.get(f"{BASE_URL}/inventory")
                print(res.json())

            elif choice == "2":
                name = input("Name: ")
                price = float(input("Price: "))
                stock = int(input("Stock: "))

                res = requests.post(f"{BASE_URL}/inventory", json={
                    "name": name,
                    "price": price,
                    "stock": stock
                })
                print(res.json())

            elif choice == "3":
                item_id = int(input("Item ID: "))
                price = float(input("New Price: "))
                stock = int(input("New Stock: "))

                res = requests.patch(f"{BASE_URL}/inventory/{item_id}", json={
                    "price": price,
                    "stock": stock
                })
                print(res.json())

            elif choice == "4":
                item_id = int(input("Item ID: "))
                res = requests.delete(f"{BASE_URL}/inventory/{item_id}")
                print(res.json())

            elif choice == "5":
                barcode = input("Enter barcode: ")
                res = requests.get(f"{BASE_URL}/fetch/{barcode}")
                print(res.json())

            elif choice == "6":
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    menu()