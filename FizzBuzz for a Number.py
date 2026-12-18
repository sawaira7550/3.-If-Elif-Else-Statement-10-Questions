def fizzbuzz_number(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 5 == 0:
        return "Buzz"
    elif n % 3 == 0:
        return "Fizz"
    else:
        return str(n)

n = int(input("Enter the number: "))
print(fizzbuzz_number(n))
