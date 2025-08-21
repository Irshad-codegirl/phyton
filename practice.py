# import sqlite3

# connection = sqlite3.connect("users.db")

# cursor = connection.cursor()


# cursor.execute(''' CREATE TABLE IF NOT EXISTS users
# (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT,password TEXT,age INTEGER)
#  ''')
# usersToInsert = [
#     ('Rubab','126363',13),
#     ('Aqsa','1887666',17),
#     ('Kiran','98787643',19)
# ]

# cursor.execute("SELECT *FROM users")
# print(cursor.fetchall())

# cursor.execute("SELECT name FROM users")
# print(cursor.fetchall())

# age = (30,)
# cursor.execute("SELECT * FROM users WHERE age=?",age)
# print(cursor.fetchall())


# age = (18,)
# cursor.execute("UPDATE users SET age = 13 WHERE age =?",age)
# print(cursor.fetchall())



# connection.commit()
# connection.close()



# #function wiith parameters
# def add(a,b):
#       return a+b
# x=add(7,8)
# print(x)
# #for loop
# for i in [2,3,4,6,8,0]:
#     if (i%2!=0):
#         continue
#     print(i)
# #break statement
# for i in range(1,101,1):
#     print(i ,end=" ")
#     if(i==50):
#         break
#     else:
#         print("Mississippi")
# print("Thank you")
# #while loop
# i=1
# while(i<=10):
#     print(i)
#     i=i+1
# #nested if-else statement
# a = 15
# b = 20
# c = 12
# if(a>b and a>c):
#     print(a,"is greatest")
# elif(b>c and b>a):
#     print(b,"is greatest")
# else:
#     print(c,"is greatest")

# import math
# print("\n\nhello world")
# print(math.floor(3.65))
# print(math.cos(3.65))
# d = 1
# f = "this is me"
# g = 3.4
# print(type(g))

# str1 = "this is my first python string "
# print(str1)
# str1 = "this is my first python string "
# print(str1.capitalize())
# str1 = "this is my first python string "
# print(str1.find("this"))
# str1 = "this is my first python string "
# print(str1.upper())
# str1 = "This is my first python string "
# print(str1.lower())
# #list
# items = ["irshad",2,3.57]
# print(items)
# items = ["irshad",2,3.57]
# items[0] = "Manish"
# print(items)
# tup1 = (1,4,6)
# print(tup1)
# print(type(tup1))
# #dictionary
# dict1 = { }
# print(type(dict1))

# dict1 ["Iqra"] = 100
# dict1 ["Sidra"] = 100
# print(dict1.get("iqra"))
# print(dict1.items())
# print(dict1.keys())

# #set
# list1 = [1,2,3,4,4,1]
# s1 = set(list1)
# print(s1)
# #input
# #var = int(input("Enter number : "))
# #print(var)
# # num1 = int(input("Enter first number : "))
# # num2 = int(input("Enter second number : "))
# # def average(num1,num2):
# #     avr = (num1 +num2)/ 2
# #     return avr
# # print("average = ",average(num1,num2))

# index = 3
# try:
#     print(index)
# except Exception as e:
#     print(e)
#  #file
# f = open("1.class","w")
# f.write("subscribe to his channel for more")
# f.close()
# f = open("1.class","r")
# content = f.read()
# f.close()
# print(content)

# # class car:
# #     name = "  "
# #     number = " "

# #     def get_car(self):
# #         self.name = input("Name please : ")
# #         self.number = input("Number please : ")
# #     def display_car(self):
# #         print(f"Name =  {self.name}")
# #         print(f"Roll No = {self.number}")

# # c1=car()

# # c1.get_car()
# # c1.display_car()

# # try:
# #     num = int(input("Enter a number: "))
# #     result = 10 / num
# # except ValueError:
# #     print("Error: Please enter a valid number!")
# # except ZeroDivisionError:
# #     print("Error: Cannot divide by zero!")

# # try:
# #     result = 10 / 0
# # except Exception as e:
# #     print(f"An error occurred: {e}")
# a = int(input("Enter 1st number : "))
# b = input("Enter arithmetic operator (+ , - ,*, /)")
# c = int(input("Enter 2nd number : "))
# if(b=='+'):
#     print(a+c)
# elif(b=='-'):
#     print(a-c)
# elif(b=='*'):
#     print(a*c)
# elif(b=='/'):
#     print(a+c)
# else:
#     print("Invalid number,try again")



           

# print("\n\n\n")

import sqlite3
connection = sqlite3.connect("gfg.db")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS emp (
 staff_number INTEGER PRIMARY KEY AUTOINCREMENT,
 fname varchar(20),
 lname varchar(30),
 gender char(1),
 date text);""")
connection.commit()
def create():
    fname = input("Enter First Name : ")
    lname = input("Enter Last Name : ")
    gender = input("Enter Gender : ")
    date = input("Enter Joining Date : ")
    cursor.execute("""INSERT INTO emp(fname,lname,gender,date)
    values (?,?,?,?) """,(fname,lname,gender,date))
    connection.commit()
    print("Added Successfully.")
def display():
    cursor.execute("""SELECT *FROM emp """)
    emp = cursor.fetchall()
    for i in emp :
        if emp:
           print(f"Staff_nmuber: {i[0]}, Fname: {i[1]}, Lname: {i[2]}, Gender: {i[3]}, Date: {i[4]}")
        else:
            print("First enter data.")
def search():
    fname = input("Enter first name to search : ")
    cursor.execute("""SELECT *FROM emp WHERE fname=? """,(fname,))
    emp = cursor.fetchone()
    if emp:
        print(emp)
    else:
        print("Not Found")
def update():
    name_to_update = input("Enter the name to update: ")
    fname = input("Enter First Name : ")
    lname = input("Enter Last Name : ")
    gender = input("Enter Gender : ")
    date = input("Enter Joining Date (DD-MM-YYYY): ")
    cursor.execute(
        """UPDATE emp SET fname = ?, lname = ?, gender = ?, date = ? WHERE fname = ?""",
        (fname, lname, gender, date, name_to_update),
    )
    connection.commit()
    print("Updated successfully.")
def delete():
    fname = input("Enter fname to delete : ")
    cursor.execute("""DELETE FROM emp WHERE fname =?""", (fname,))
    connection.commit()
    print("Deleted successfully.")

while(True):
        print("\n")
        print("1.Added")
        print("2.Display")
        print("3.Search")
        print("4.Update")
        print("5.Deleted")
        print("6.Terminating..")
        choice = int(input("Enter your choice : "))
        if choice==1:
            create()
        elif choice==2:
            print("****************************************************************\n")
            display()
            print("\n****************************************************************")
        elif choice==3:
            search()
        elif choice==4:
            update()
        elif choice ==5:
            delete()
        elif choice==6:
            print("Exit")  
            break
        else:
            print("Invalid choice,Try again")    
    

           