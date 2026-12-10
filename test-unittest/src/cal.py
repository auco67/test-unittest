def add(a:int, b:int):
    return a + b

def sub(a:int, b:int):
    return a -b

def multi(a:int, b:int):
    return a * b

def division(a:int, b:int):
    return a / b

def calc(operation:str):

    if operation == "+":
        def add(*args:int)->int:
            return sum(args)
        return add

    elif operation == "-":
        def sub(*args:int)->int:
            if not args:
                return 0
            result = args[0]
            for n in args[1:]:
                result -= n
            return result
        return sub

    elif operation == "*":
        def multi(*args:int)->int:
            result = 1
            for n in args:
                result *= n
            return result
        return multi

    elif operation == "/":
        def division(*args:int)->int:
            if not args:
                return 0
            result = args[0]
            for n in args[1:]:
                result /= n
            return result
        return division

if __name__ == "__main__":
    func = calc("/")
    print(func(50,5,2))