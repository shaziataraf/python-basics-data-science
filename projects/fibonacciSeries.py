def fibonacci_series(n):
    a = 0
    b = 1

    for _ in range(n):
        print(a, " ", )
        c = a + b
        a = b
        b = c

if __name__ == "__main__":
    try:
        print("#####-Enter an Integer to generate fibonacci series-#####")
        Integer = input(" ")
        print("Fibonacci Series upto", Integer, "terms is:")
        fibonacci_series(int(Integer))
    except:
        print("Invalid input, please try again.")