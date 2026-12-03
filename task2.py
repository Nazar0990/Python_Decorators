
from datetime import datetime


def show_time(func):
    def wrapper(*args, **kwargs):
        start = datetime.now()
        print("Початок виконання:", start)

        result = func(*args, **kwargs)

        end = datetime.now()
        print("Завершення виконання:", end)

        return result

    return wrapper


@show_time
def calculate():
    print("Функція виконується...")
    return 10 + 20


result = calculate()
print("Результат:", result)
