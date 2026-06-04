def bubble_sort(array):
    n = len(array)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True
                print(f"Swapped {array[j + 1]} and {array[j]}: {array}")
        if not swapped:
            break
    return array

if __name__ == "__main__":
    try:
        input_array = input("Enter an array of numbers: ")
        array = list(map(int, input_array.split()))
        print("Original array:", array)
        sorted_array = bubble_sort(array)
        print("Sorted array:", sorted_array)
    except ValueError:
        print("Please enter valid integers separated by spaces.")