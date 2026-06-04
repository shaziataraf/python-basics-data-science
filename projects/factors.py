def factors(n):
    for i in range(1, n + 1):
        if n % i == 0:
            print(i)

if __name__ == "__main__":
    try:
        print("#####-Enter an Integer to find its Factors-#####")
        Integer = input(" ")
        print("Factors of", Integer, "are:")
        factors(int(Integer))
    except:
        print("Invalid input, please try again.")