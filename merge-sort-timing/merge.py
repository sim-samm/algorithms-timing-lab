'''
To compile and run: 
1. Install the latest version of python
2. pip install numpy
3. Rename file with .py extension
4. Run the program using command python bubble_sort.py
'''

import numpy as np

# Simeon Sammons
# CS350
# HW 4
# 10/28/24

# This file will be used to implement the merge sort algorithm. The algorithm
# used will be non-recursive. Each pair of elements will be merged, then
# each pair, this process repeats until the array is sorted.



#Merges two arrays in non-decreasing order into one array in non-decreasing order
#Arguments: two arrays and a destination array (assumes dest is large enough)
#Returns: merged destination array
def merge(slice1: np.array, slice2: np.array, dest: np.array) -> np.array:
    i, j, k = 0, 0, 0 #iteraters for each array
    p = slice1.size
    q = slice2.size
    while i < p and j < q: #done when one array has been completely moved
        if slice1[i] <= slice2[j]: #move from slice 1
            dest[k] = np.copy(slice1[i])
            i += 1
        else: #move from slice 2
            dest[k] = np.copy(slice2[j])
            j += 1
        k += 1
    
    if i == p: #Add the rest of slice2 to dest
        dest[k:] = np.copy(slice2[j:q])
    else: #Add the rest of slice1 to dest
        dest[k:] = np.copy(slice1[i:p])
    
    return dest
        


#Sorts an array using an iterative merge sort algorithm
#Argument: an array. Returns: sorted array
def merge_sort(unsorted: np.array) -> np.array:
    length = unsorted.size #length of input
    sorted = np.zeros(length, dtype=int) #extra array
    s = 1 #initial slice size
    while (s * 2) <= length: #ensures at least 2 slices
        m = 0 #initial index of merge
        while m <= (length - s*2):
            mid = m+s #middle of two slices
            end = m+2*s #end of two slices
            unsorted[m:end] = np.copy(merge(unsorted[m:mid], unsorted[mid:end], sorted[m:end]))
            m += 2*s #move to next merge
        if not m == length: #missed a merge
            prev = m - 2*s #previous slice
            unsorted[prev:] = np.copy(merge(unsorted[prev:m], unsorted[m:], sorted[prev:]))
        s *= 2 #double slice size
    return unsorted
    



#Generates a random sized array from 0 - 20, with values 0 - 100.
#Arguments: a seed, and size. Returns: an array
def random_array(seed: int, size: int) -> np.array:
    np.random.seed(seed) #sets seed 
    return np.random.randint(0, 100, size) #create random elements




def main():
    # Get input from user
    good_input = False
    while not good_input:
        try:
            size = int(input("Enter a size for the array: "))
            seed = int(input("Enter a seed for random generator: "))
            good_input = True
        except ValueError:
            print("Please enter a whole number.")


    #Print results
    print("\nRandomly generated array:")
    unsorted = random_array(seed, size)
    # unsorted = random_array(1, 10)
    print(*unsorted, sep=", ")

    print("\nThe sorted array:")
    sorted = merge_sort(unsorted)
    print(*sorted, sep=", ")



if __name__ == "__main__":
    main()