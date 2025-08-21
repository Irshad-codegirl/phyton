# variable
x = 10

# display variable value
print(x)

# display string
print("Hy Name is Faisal")
# x = input()
# print('Hello, ' + x)

x = 20
y = 10

# arthmetic operators
sum = x + y
sub = x - y
mul = x * y
div = x / y

div = int(div)

print("Sum = ", sum)
print("Sub = ", sub)
print("mul = ", mul)
print("div = ", div)

day = input("please give day: ")

# conditions
if day.lower() == "sunday":
    print("its holiday")
    print("you don't have to go to the school")
    if day == "asd":
        x = 10
    print("asda")    
elif day.lower() == "saturday":
    print("it's half day, you will come early")
else:
    print("go to school")


# while
x = 1
while(x <= 10):
    print(x)
    x = x + 1

# for loop
for i in range(1, 11):
    print(i, " x ", 2, " = ", i*2)
    print(f"{i} x 2 = {i*2}")

# funtions
def sum(x, y):
    return x + y

# conditional operators (and , or)
x = int(input())

if x < 10 or x > 20:
    print("x is in range")


# Data structures
# array
arr = [10, "asd", 20.5]

# dictionary
_dict = { "name": "Faisal", "class": 10, "cgpa": 2.15 }

for x, y in _dict.items():
    print(x, y)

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