'''Python Functions
A function is a block of code which only runs when it is called.

You can pass data, known as parameters, into a function.

A function can return data as a result.


Creating a Function
In Python a function is defined using the def keyword:
def keyword:

def hi():
        print("Hello from a function")


# calling of fun
hi()
hi()



# my_function()
Calling a Function
To call a function, use the function name followed by parenthesis:

def my_function():
    print("disha")
    print("Hello from a function")
    print("hello")

my_function()



Arguments
Information can be passed into functions as arguments.

Arguments are specified after the function name, inside the parentheses.
You can add as many arguments as you want, just separate them with a comma.

The following example has a function with one argument (fname).
When the function is called, we pass along a first name,
which is used inside the function to print the full name:


def my_function(x):
    print(x + " is my name")



my_function("Rahul")
my_function("Meera")


Parameters or Arguments?
The terms parameter and argument can be used for the same thing:
    information that are passed into a function.



Number of Arguments
By default, a function must be called with the correct number of arguments.

Meaning that if your function expects 2 arguments,
you have to call the function with 2 arguments, not more, and not less

def my_function(fname, lname):
    print(lname + " " + fname)

my_function("raj", "rohon")

# Arbitrary Arguments, *args

#Arbitrary Arguments, *args
If you do not know how many arguments that will be passed
into your function,
add a * before the parameter name in the function definition.

This way the function will receive a tuple of arguments,
and can access the items accordingly:


def my_function(*kids):
    #print("The youngest child is " + str(kids))
    print("The youngest child is " + str(kids))


my_function("Email", "Tobias", "Linus")


def hi(*foods):
    print("my favourite: " + foods[1])


hi("maggi", "pizza", "sweet")


def fruits(*fruitlist):
    print("I like:", fruitlist[0])
    print("I like:", fruitlist[1])
    print("I like:", fruitlist[2])


fruits("mango", "banana", "apple")




Keyword Arguments
You can also send arguments with the key = value syntax.
This way the order of the arguments does not matter.


def my_function(child3, child2, child1):
    print("The youngest child is " + child2)


my_function(child1="pratulya", child2="rahul", child3="raj")






def my_function(country="India"):
    print("I am from " + country)

my_function("Sweden")
my_function("India")
my_function()
my_function()

Passing a List as an Argument
You can send any data types of argument to a function (string, number,
list, dictionary etc.), and it will be treated as the same data type
inside the function.

E.g. if you send a List as an argument, it will still be a List when
it reaches the function:

def my_function(food):
    for x in food:
        print(x)

fruits = ["apple", "banana", "cherry"]
flower = ["rose", "mogra", "chafa"]
my_function(fruits)

Return Values
To let a function return a value, use the return statement:

def my_function(x):
    return 5 * x

print(my_function(3))
print(my_function(5))
print(my_function(9))

def myfun():
    x = "hello World!"
    y = "C programming"
    print(x, y)
myfun()
myfun()

def add_nums(num1, num2):
    sum = num1 + num2
    print(sum)
add_nums(3, 4)



def fun(*n):
    return n

print(fun("disha",45))

'''