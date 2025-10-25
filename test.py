import functools 

def decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper


# timer 
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        import time
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Finished on {func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper


# waste some time
@timer
def waste_time(n):
    total = 0
    for i in range(n):
        total += i ** 200000
    return total