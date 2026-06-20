def check_even_odd(num):
    if num % 2 == 0:
        print("Number is Even")
    else:
        print("Number is Odd")


def check_prime(num):
    if num <= 1:
        print("Not a Prime Number")
        return

    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            return

    print("Prime Number")


print("Even/Odd & Prime Checker")

number = int(input("Enter a number: "))

check_even_odd(number)
check_prime(number)