# # decorators
# def my_decorator(func):
#     def wrapper():
#         print("function se pehly ")
#         func() #asal function
#         print("function ky bd call")
#     return wrapper
    
# # def say_hello():
# #         print("hello hussain")
# # decorated_function=my_decorator(say_hello)
# # decorated_function()

# @my_decorator
# def say_hello():
#     print("hi shoby")

# say_hello()


def check_login(func):
    def wrapper():
        print("login check ho rha ha ")
        func() #asal function
        print("log out hogya")
    return wrapper
@check_login
def view_profile():
    print("hussain ka profile dikh rha hai")
view_profile()    

