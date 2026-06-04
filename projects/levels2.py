def hollow_diamond(level):
    if level % 2 == 0:
     n = level // 2 
    else:
     n = (level // 2) + 1
    for i in range(1, n + 1):
        stars = 2 * i - 1
        if stars == 1:
            print(" " * (n - i) + "*" * stars + " " * (n - i))
        else:
            space = " " * (2 * i -3)
            print(" " * (n - i) + "*" + space + "*" + " " * (n - i))
    if level % 2 == 0:
        space = " " * (level -3)
        print( "*" + space + "*")
    for i in range(n - 1, 0, -1):
        stars = 2 * i - 1
        if stars == 1:
            print(" " * (n - i) + "*" * stars + " " * (n - i))
        else:
            space = " " * (2 * i -3)
            print(" " * (n - i) + "*" + space + "*" + " " * (n - i))

def inverted_right_pyramid(n):
    for i in range(n, 0, -1):
        stars = i
        print(" " * (n - i) + "*" * stars)

def hollow_inverted_right_pyramid(n):
    for i in range(n, 0, -1):
        stars = i
        if (stars == 1 or stars == n):
            print(" " * (n - i) + "*" * stars)
        else:
            space = " " * (stars -2)
            print(" " * (n - i) + "*" + space + "*")

def hollow_inverted_right_double_pyramid(level):
    if level % 2 == 0:
     n = level // 2 
    else:
     n = (level // 2) + 1
    for i in range(n, 0, -1):
        stars = i
        if (stars == 1 or stars == n):
            print(" " * (n - i) + "*" * stars)
        else:
            space = " " * (stars -2)
            print(" " * (n - i) + "*" + space + "*")
    for i in range(1, n + 1):
        stars = i
        if level % 2 != 0 and stars == 1:
            continue
        if (level % 2 == 0 and (stars == 1 or stars == n) or (level % 2 != 0 and stars == n)):
            print(" " * (n - i) + "*" * stars)
        else:
            space = " " * (stars -2)
            print(" " * (n - i) + "*" + space + "*")

if __name__ == "__main__":
    try:
        print("#####-WHAT TYPE OF PYRAMID DO YOU WANT?-#####")
        pyramid_type = input("For Hollow Pyramid Enter 'h' \nFor Inverted Right Pyramid Enter 'i' \nFor Hollow Inverted Right Pyramid Enter 'hi' \nFor Hollow Inverted Right Double Pyramid Enter 'hd '\nENTER VALUE: ")
        if pyramid_type == 'h':
            print("You have selected Hollow Pyramid")
            level = input("Enter the Level:  ")
            hollow_diamond(int(level))
        elif pyramid_type == 'i':
            print("You have selected Inverted Right Pyramid")
            level = input("Enter the Level:  ")
            inverted_right_pyramid(int(level))
        elif pyramid_type == 'hi':
            print("You have selected Hollow Inverted Right Pyramid")
            level = input("Enter the Level:  ")
            hollow_inverted_right_pyramid(int(level))
        elif pyramid_type == 'hd':
            print("You have selected Hollow Inverted Right Double Pyramid")
            level = input("Enter the Level:  ")
            hollow_inverted_right_double_pyramid(int(level))
        else:
            print("Invalid pyramid type selected.")
    except:
        print("Invalid input, please try again.")