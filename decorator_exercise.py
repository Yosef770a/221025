#Q1
# def my_decorator(func):
#     def wrapper():
#         print("start function")
#         func()
#         print("end function")
#     return wrapper

# @my_decorator
# def my_func():
#     print("Yemot HAMSHIACH")

# my_func()


#Q2
# import datetime
# def time_run(func):
#     def wrapper():
#         print("start time", datetime.datetime.now())
#         func()
#         print("end time", datetime.datetime.now())
#     return wrapper

# @time_run
# def my_func():
#     print("Yemot HAMSHIACH")

# my_func()



          
#Q3
# def log_arguments(func):
#     def wrapper(*args):
#         print("Decorator print befor the function run" ,*args)
#         func(*args) 
#     return wrapper


# @log_arguments
# def greet(name, age, info):
#     print("function run", name, age, info)
#     return name, age, info

# greet("Shmuel", 25, "CTO")



#Q4
# def upper_decorator(func):
#     def wrapper(*args):
#         func_return = func(*args)
#         if isinstance(func_return, str):
#             print(func_return.upper())
#         return func_return
#     return wrapper

# @upper_decorator
# def my_func(arg):
#     return arg
# my_func("yemot")


#Q5
# def count_calls(func):
#     def wrapper(*args):
#         wrapper.count += 1
#         print(wrapper.count)
#         return func(*args)
#     wrapper.count = 0
#     return wrapper


# @count_calls
# def my_func(arg):
#     return arg

# my_func("yemot")
# my_func("yemot")
# my_func("yemot")



#Q5
# def count_calls(func):
#     def wrapper(*args):
#         wrapper.count += 1
#         print(wrapper.count)
#         return func(*args)
#     wrapper.count = 0
#     return wrapper


# @count_calls
# def my_func(arg):
#     return arg

# my_func("yemot")
# my_func("yemot")
# my_func("yemot")

