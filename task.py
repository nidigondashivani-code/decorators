#task-1

def hello_decorator(func):
    def wrapper():
        print("Hello! I am about to run.")
        func()
        print("Done! That was easy.")
    return wrapper

@hello_decorator
def greet():
    print("Welcome to Python programming!!")

greet()


#task-2
def double(func):
    def wrapper():
        return 2*func()
    return wrapper

@double
def product():
    return 10
print(product())

#task-3
def make_upper(func):
    def wrapper():
        result = func().upper()
        return result
    return wrapper

@make_upper
def greet():
    return "welcome home"
print(greet())

#task-4
def check_password(func):
    def wrapper():
        password=input("Enter the password:")
        if password=="python123":
            print("Access")
            func()
        else:
            print("Denied")
    return wrapper

@check_password
def greet():
    print("Welcome!you have accessed the login page")
greet()

#task-5
def announce(func):
    def wrapper():
        print("Hey!! I am here")
        func()
        print("Working!!")
    return wrapper

@announce
def greet():
    print("Hi!!")

greet()
greet()
greet()




