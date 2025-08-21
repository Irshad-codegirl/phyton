# # class Library:
# #     def __init__(self):
# #         self.books = []

# #     def add_book(self, book_name):
# #         self.books.append(book_name)
# #         print(f"Added book: {book_name}")

# #     def remove_book(self, book_name):
# #         if book_name in self.books:
# #             self.books.remove(book_name)
# #             print(f"Removed book: {book_name}")
# #         else:
# #             print(f"Book not found: {book_name}")

# #     def display_books(self):
# #         print("Books in the library:")
# #         for book in self.books:
# #             print(f"- {book}")

# # # Example usage:
# # library = Library()
# # library.add_book("Python Programming")
# # library.add_book("Data Structures")
# # library.display_books()
# # library.remove_book("Python Programming")
# # library.display_books()




# # class ToDoList:
# #     def __init__(self):
# #         self.tasks = []

# #     def add_task(self, task):
# #         self.tasks.append({"task": task, "completed": False})
# #         print(f"Task added: {task}")

# #     def complete_task(self, task):
# #         for t in self.tasks:
# #             if t["task"] == task:
# #                 t["completed"] = True
# #                 print(f"Task marked as complete: {task}")
# #                 return
# #         print(f"Task not found: {task}")

# #     def view_tasks(self):
# #         if not self.tasks:
# #             print("No tasks in the list!")
# #             return
# #         print("\nTo-Do List:")
# #         for t in self.tasks:
# #             status = "Done" if t["completed"] else "Pending"
# #             print(f"- {t['task']} ({status})")
# #         print()

# # # Main Program
# # todo = ToDoList()

# # while True:
# #     print("1. Add a task")
# #     print("2. Mark a task as complete")
# #     print("3. View all tasks")
# #     print("4. Exit")

# #     choice = input("Enter your choice (1-4): ")

# #     if choice == "1":
# #         task = input("Enter the task to add: ")
# #         todo.add_task(task)
# #     elif choice == "2":
# #         task = input("Enter the task to mark as complete: ")
# #         todo.complete_task(task)
# #     elif choice == "3":
# #         todo.view_tasks()
# #     elif choice == "4":
# #         print("Goodbye! Have a productive day!")
# #         break
# #     else:
# #         print("Invalid choice. Please select 1, 2, 3, or 4.")


# import sqlite3

# # Database connection
# conn = sqlite3.connect("chat_tasks.db")
# cursor = conn.cursor()

# # Create a table for tasks/messages
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS chat (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     user TEXT ,
#     message TEXT,
#     timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
# )
# """)
# conn.commit()

# # Functions
# def add_message(user, message):
#     cursor.execute("INSERT INTO chat (user, message) VALUES (?, ?)", (user, message))
#     conn.commit()
#     print("Message added successfully!")

# def view_messages():
#     cursor.execute("SELECT * FROM chat ORDER BY timestamp DESC")
#     rows = cursor.fetchall()
#     if rows:
#         print("\nChat Messages:")
#         for row in rows:
#             print(f"{row[3]} - {row[1]}: {row[2]}")
#     else:
#         print("No messages in the chat yet.")

# def delete_message(message_id):
#     cursor.execute("DELETE FROM chat WHERE id = ?", (message_id,))
#     conn.commit()
#     print(f"Message with ID {message_id} deleted successfully!")

# # Main Program
# while True:
#     print("\nChat Task Options:")
#     print("1. Add a message")
#     print("2. View all messages")
#     print("3. Delete a message by ID")
#     print("4. Exit")

#     choice = input("Enter your choice (1-4): ")

#     if choice == "1":
#         user = input("Enter your name: ")
#         message = input("Enter your message: ")
#         add_message(user, message)
#     elif choice == "2":
#         view_messages()
#     elif choice == "3":
#         message_id = int(input("Enter the message ID to delete: "))
#         delete_message(message_id)
#     elif choice == "4":
#         print("Goodbye!")
#         break
#     else:
#         print("Invalid choice. Please try again.")

# # Close the database connection
# conn.close()
cars = [
    {
        "name": "BMW",
        "Model": "SUB",
        "prices": [10, 9, 7]
    },
    {
        "name": "BMW",
        "Model": "SUB",
        "prices": [10, 9, 7]
    }
]
print(cars)