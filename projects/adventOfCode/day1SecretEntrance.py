from pa    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "adventOfCode" /thlib import Path

def secret_entrance(array):
    startPoint = 50
    password = 0
    n = len(array)
    for i in range(n):
        arrayItem = array[i]
        direction = arrayItem[0]
        steps = int(arrayItem[1:])
        if direction == 'R' or direction == 'r': 
            startPoint, wraps = circular_count(startPoint, steps)
            # print(f"Moved Right {steps} steps to {startPoint} with {wraps} wraps.")
            password = password + wraps
        elif direction == 'L' or direction == 'l': 
            startPoint, wraps = circular_count(startPoint, -steps)
            # print(f"Moved Left {steps} steps to {startPoint} with {wraps} wraps.")
            password = password + wraps

    return password

def circular_count(value, change):
    raw_result = value + change
    # Wrap between 0 and 99
    result = raw_result % 100
    # Number of times we crossed the 0 point
    if value >= 0 and (-99) <= raw_result <= 0:
       wraps = 1
    elif value < 0 and (99) >= raw_result >= 0:
       wraps = 1
    else:
       wraps = abs(raw_result // 100)

    return result, wraps

def convert_input_to_array():
 "day1Input.txt"
    # file_path = project_root / "adventOfCode" / "tempInput.txt"
    with open(file_path, "r") as f:
        array = [line.strip() for line in f]
    return array


if __name__ == "__main__":
    try:
        # input_array = input("Enter the dial instructions (e.g., R10 L5 R20): ")
        # array = input_array.split()
        # print("Dial instructions:", array)
        array = convert_input_to_array()
        password = secret_entrance(array)
        print("The Password is:", password)
    except Exception as e:
        print("An error occurred:", e)