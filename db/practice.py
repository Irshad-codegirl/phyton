import sqlite3
connection = sqlite3.connect('ahmad1.db')
cursor = connection.cursor()
cursor.execute(""" CREATE TABLE IF NOT EXISTS user (
 id integer PRIMARY KEY AUTOINCREMENT,
 name text,
 rollno integer,
 gender text,
 color text )
""")
connection.commit()
def add_user():
    name = input("Enter Name : ")
    rollno =int(input("Enter Roll No : "))
    gender = input("Enter Gender : ")
    color = input("Enter color : ")
    cursor.execute("""INSERT INTO user (name,rollno,gender,color)
    values (?, ?, ?, ?)  """,(name,rollno,gender,color))
    connection.commit()
    print("User added successfully.")
def display_user():
    cursor.execute(""" SELECT *FROM user  """)
    user = cursor.fetchall()
    for users in user:
       if users:
        print(f"ID: {users[0]},  Name: {users[1]},  Roll No:{users[2]},  Gender:{users[3]},  Color:{users[4]}")
       else:
        print("Please enter information about user")
def serach():
    id = int(input("Enter ID to serach : "))
    name = input("Enter Name to search : ")
    cursor.execute("""SELECT *FROM user WHERE id = ? AND name =? """,(id,name))
    user = cursor.fetchone()
    if user:
      print(user)
    else:
       print("Not Found")
def update():
    id=int(input("Enter id"))
    name = input("Enter Name : ")
    rollno =int(input("Enter Roll No : "))
    gender = input("Enter Gender : ")
    color = input("Enter color : ")
    cursor.execute("""UPDATE user SET name = ?,rollno = ?,gender = ?,color = ? where id=?""",(name,rollno,gender,color, id))
    connection.commit()
    print("Updated successfully.")
def delete():
    user_id = int(input("Enter ID to delete : "))
    cursor.execute(" DELETE from user where id = ? ",(user_id,))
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
            add_user()
        elif choice==2:
            display_user()
        elif choice==3:
            serach()
        elif choice==4:
            update()
        elif choice ==5:
            delete()
        elif choice==6:
            print("Teminated")  
            break
        else:
            print("Invalid choice,Try again")    