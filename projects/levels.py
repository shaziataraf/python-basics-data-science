
def odd_pyramid(n):
    for i in range(1, n + 1):
        stars = 2 * i - 1
        print(" " * (n - i) + "*" * stars + " " * (n - i))

def inverted_odd_pyramid(n):
    for i in range(n, 0, -1):
        stars = 2 * i - 1
        print(" " * (n - i) + "*" * stars + " " * (n - i))

def diamond(level):
    if level % 2 == 0:
     n = level // 2 
    else:
     n = (level // 2) + 1
    for i in range(1, n + 1):
        stars = 2 * i - 1
        print(" " * (n - i) + "*" * stars + " " * (n - i))
    if level % 2 == 0:
        print( "*" * (level - 1))
    for i in range(n - 1, 0, -1):
        stars = 2 * i - 1
        print(" " * (n - i) + "*" * stars + " " * (n - i))
# We want to display only 6 lines of level 6 is selected    

if __name__ == "__main__":
    try:
        print("#####-WHAT TYPE OF PYRAMID DO YOU WANT?-#####")
        pyramid_type = input("For Odd Pyramid Enter 'o' \nFor Inverted Odd Pyramid Enter 'i' \nFor Diamond Enter 'd'\nENTER VALUE: ")
        if pyramid_type == 'o':
            print("You have selected Odd Pyramid")
            level = input("Enter the Level:  "). n k
            odd_pyramid(int(level))
        elif pyramid_type == 'i':
            print("You have selected Inverted Odd Pyramid")
            level = input("Enter the Level:  ")
            inverted_odd_pyramid(int(level))
        elif pyramid_type == 'd':
            print("You have selected Diamond")
            level = input("Enter the Level:  ")
            diamond(int(level))
        else:
            print("Invalid pyramid type selected.")
    except:
        print("Invalid input, please try again.")