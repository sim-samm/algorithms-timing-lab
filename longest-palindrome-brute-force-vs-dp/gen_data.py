import numpy as np
import timeit
from longest_palindrome import pal_iter, Palindrome

'''
To compile and run: 
1. Install the latest version of python
2. pip install numpy
3. pip install timeit
4. Run the program using command python gen_data.py
'''

# Simeon Sammons
# CS350
# Dynamic Programming HW
# 12/02/24

'''
This file will be used to write the search times for both the iterative and
dynamic functions for finding the longest palindromic substrings. Random 
arrays of characters 'A', 'G', 'C', and 'T' will be generated for for each 
function. Time for the generatioin of the matric will not be included in the 
runtime analysis. Results will be timed and plotted for comparison.
'''


#Generates a random sized array 
#Arguments: a seed, and size. Returns: an array
def randstr(length: int, seed: int=None) -> str:
    if seed is not None:
        np.random.seed(seed) 
    return ''.join(np.random.choice(['A'], size=length)) 
    # return ''.join(np.random.choice(['A', 'G', 'C', 'T'], size=length)) 


#Open write files
i_file =  open("iterative.txt", "w")
d_file =  open("dynamic.txt", "w")


lengths = [100, 1, 10, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000] #Lengths of test strings
runs = 1 #number of runs per length

#Generate times for each size of plot (x is length, y is time)
for length in lengths:
    #Get times 
    i_time = timeit.timeit(lambda: pal_iter(randstr(length)), number=runs)
    pali = Palindrome(randstr(length)) #inits memo table
    d_time = timeit.timeit(lambda: pali.find_longest(), number=runs)

    #Write to file
    i_file.write(f"{length},{i_time/runs}\n")
    d_file.write(f"{length},{d_time/runs}\n")


#Close files
i_file.close()
d_file.close()


#Testing
if __name__ == "__main__":
    pass
    # length = int(input("Enter size for string: "))
    # seed = int(input("Enter a seed: "))
    # print(random_string(seed, length))