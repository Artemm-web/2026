from decorator import unique_elements

@unique_elements
def get_list():
    return [1, 2, 2, 3, 4, 4, 5, 5]

print(get_list())
