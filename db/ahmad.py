import sqlite3

Connection = sqlite3.connect('backend.db')
cursor = Connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS cars (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        model TEXT,
        price INTEGER
    )
""")
Connection.commit()

def add_car():
    name = input("Enter Name: ")
    model = input("Enter Model: ")
    price = int(input("Enter Price: "))
    cursor.execute("""
        INSERT INTO cars (name, model, price)
        VALUES (?, ?, ?)
    """, (name, model, price))
    Connection.commit()
    print("Car added successfully!")

def view_car():
    cursor.execute("SELECT * FROM cars")
    cars = cursor.fetchall()
    if cars:
        for car in cars:
            print(f"ID: {car[0]}, Name: {car[1]}, Model: {car[2]}, Price: {car[3]}")
    else:
        print("No cars found.")

def search_car():
    name = input("Enter name to search: ")
    cursor.execute("SELECT * FROM cars WHERE name = ?", (name,))
    car = cursor.fetchone()
    if car:
        print(f"ID: {car[0]}, Name: {car[1]}, Model: {car[2]}, Price: {car[3]}")
    else:
        print("Car not found.")

def update_car():
    id = input("Enter ID to update: ")
    name = input("Enter New Name: ")
    model = input("Enter New Model: ")
    price = int(input("Enter New Price: "))
    cursor.execute("""
        UPDATE cars
        SET name = ?, model = ?, price = ?
        WHERE id = ?
    """, (name, model, price, id))
    Connection.commit()
    print("Car updated successfully.")

def delete_car():
    id = input("Enter car ID to delete: ")
    cursor.execute("SELECT * FROM cars WHERE id = ?", (id,))
    car = cursor.fetchone()
    if car:
        cursor.execute("DELETE FROM cars WHERE id = ?", (id,))
        Connection.commit()
        print("Car deleted successfully.")
    else:
        print("Car not found.")


while True:
    print("\n")
    print("1.Add car")
    print("2.View all cars")
    print("3.Search car by name")
    print("4.Update car")
    print("5.Delete car")
    print("6.Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_car()
    elif choice == "2":
        view_car()
    elif choice == "3":
        search_car()
    elif choice == "4":
        update_car()
    elif choice == "5":
        delete_car()
    elif choice == "6":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")

 # Close the connection
Connection.close()
