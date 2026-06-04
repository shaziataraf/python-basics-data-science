import numpy as np

def quantiles(array):

    # Different sample data
    data = np.array(array)   

    # Compute the quintiles
    quintiles = np.percentile(data, [20, 40, 60, 80])

    print("20th percentile (quintile 1):", quintiles[0])
    print("40th percentile (quintile 2):", quintiles[1])
    print("60th percentile (quintile 3):", quintiles[2])
    print("80th percentile (quintile 4):", quintiles[3])

def quartiles():

    # Different sample data
    data = np.array(array)   

    # Compute the quartiles
    quartiles = np.percentile(data, [25, 50, 75, 100])

    print("25th percentile (quartile 1):", quartiles[0])
    print("50th percentile (quartile 2 - median):", quartiles[1])
    print("75th percentile (quartile 3):", quartiles[2])
    print("100th percentile (quartile 4):", quartiles[3])
    
if __name__ == "__main__":
    input_array = input("Input the array to see the quantiles calculation...")
    array = list(map(int, input_array.split()))
    quantiles(array)