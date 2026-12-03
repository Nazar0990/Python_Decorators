
def show_arguments(func):
    def wrapper(*args, **kwargs):
        if args or kwargs:
            print("Отримані аргументи:", args, kwargs)
        else:
            print("Функція не отримала аргументів")

        return func(*args, **kwargs)

    return wrapper


@show_arguments
def greet(name, age):
    print("Привіт!", name)
    print("Вік:", age)


@show_arguments
def hello():
    print("Привіт!")


greet("Назар", 16)
print()

hello()
