def palindrome(string):
    reverse_string = string[::-1]
    if string == reverse_string:
        print(f'"{string}" is a palindrome.')
    else:
        print(f'"{string}" is not a palindrome.')


if __name__ == "__main__":
    try:
        print("#####-Enter a set of numbers or a string-#####")
        string = input(" ")
        palindrome(string)
    except:
        print("Invalid input, please try again.")