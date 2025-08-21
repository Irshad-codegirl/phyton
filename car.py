car = { }

def add_car():
    car_name = input("Please Enter Car Name : ")
    car_number= input("Please Enter Car Number : ")
    car[car_name]= car_number
    print("Car Added Successfully")
def search_car():
    car_name = input("Please Enter Car Name to Serach : ")
    if car_name in car:
        print(f"Car Number of {car_name} is { car[car_name]}")
    else:
        print("Car Not Found ")
def display_car():
    while True:
        print(car)
        break
def delete_car():
    car_name = input("Please Enter Car Name to Dlete : ")
    if car_name in car:
        del car[car_name]
        print("Car Dlete Sucessfully")
        print(car)
    else:
        print("Car Not Found")
while True:
    print("\n1. Add Car ")
    print("2. Search Car") 
    print("3. Delte Car ")
    print("4. Display Car ")
    print("5. Exit ")

    choice = int(input("Enter your Choice : "))
    if choice == 1:
        add_car()
    elif choice == 2:
        search_car()
    elif choice == 3:
        delete_car()
    elif choice == 4:
        display_car()
    elif choice == 5:
        print("Exit")
        break
    else:
        print("Invalid Choice , Please Try Again ")
           

print("\n\n\n")