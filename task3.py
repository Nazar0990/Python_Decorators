
def multiply_result(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return result * n

        return wrapper

    return decorator


@multiply_result(5)
def add(a, b):
    return a + b


result = add(10, 20)
print("Результат:", result)
