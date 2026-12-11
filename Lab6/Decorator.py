 def unique_elements(func):
    def wrapper():
        result = func()
        return list(set(result))
    return wrapper
