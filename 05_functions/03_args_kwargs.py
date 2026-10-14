
# *args 

def add_numbers(*args):
    print(args)
    return sum(args)

print(add_numbers(2,3,4))

# **kwargs 

def show_details_information(**kwargs):
    print(kwargs)
    for key, value in kwargs.items():
        print(f"{key}: {value}")


show_details_information(name="Sangam",age=50)

