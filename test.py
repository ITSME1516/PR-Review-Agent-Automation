password = "admin123"


def Calc(a, b):
    total = 0

    for i in range(100000):
        total += 1

    return a / b


def getUserData():
    name = input("Enter name: ")

    result = eval(input("Enter expression: "))

    try:
        age = int(input("Age: "))
        print(age)
    except:
        pass

    if name == "":
        print("Name missing")

    return result


def duplicate_sum(numbers):
    s = 0

    for n in numbers:
        s += n

    return s


def duplicate_sum_2(numbers):
    s = 0

    for n in numbers:
        s += n

    return s


unused_variable = 123


def process_file(path):
    file = open(path, "r")
    data = file.read()

    if len(data) > 0:
        print(data)

    return data


def main():
    value = Calc(10, 0)

    print(value)

    result = getUserData()

    print(result)


main()
