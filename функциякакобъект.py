# def say_hi():
#     print("Привет, мир!")
# say_hi()
# other = say_hi
# other()

# def cube(x):
#     return x**3

# n1 = cube
# n2 = cube
# print(n1(2))
# print(n2(3))


# def get_five():
#     return 5

# print(type(get_five), type(get_five()))


# def say_hello():
#     print("Привет!")

# def run(action):
#     action()
# run(say_hello)

# def double(x):
#     return x*2

# def apply(action, number):
#     return action(number)

# result = apply(double, 6)
# print(result)



# def add_ten(x):
#     return x + 10

# def transform(values, action):
#     result = []
#     for item in values:
#         result.append(action(item))
#     return result

# numbers = [1, 2, 3]
# new_numbers = transform(numbers, add_ten)
# print(new_numbers)


# def factory():
#     def worker():
#         print("Работает")
#     return worker

# func = factory()
# func()


# def make_adder(value):
#     def adder(x):
#         return x + value
#     return adder

# add_five = make_adder(5)
# print(add_five(7))


def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

c = make_counter()
print(c())
print(c())
print(c())
print(c())

