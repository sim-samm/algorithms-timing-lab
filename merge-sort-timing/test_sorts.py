import pytest
import numpy as np
from merge import merge_sort 

'''
To compile and run: 
1. Install the latest version of python
2. pip install numpy
3. pip install pytest
4. Run the program using command pytest test_sorts.py
'''

# Simeon Sammons
# CS350
# HW 4
# 10/31/24

# This file will be used for unit testing both the merge sort and functions. 
# The unit tests will compare the output of the functions with the numpy.sort 
# function. 

#Successful tests return true and false otherwise. Each test will be 
# ran with 10 randomly generated arrays of differnt lengts. 



#Generates a random sized array from 0 - 20, with values 0 - 100.
#Arguments: a seed. Returns: an array
@pytest.fixture
def random_array(request) -> np.array:
    np.random.seed(request.param) #sets seed using parameterize
    rand_size = np.random.randint(0, 10000) #create random size
    rand_array = np.random.randint(0, 100, rand_size) #create random elements
    return rand_array



#Tests selection sort function against the built-in sort function
#with ten random arrays
#Argument: random array generator. #Returns: Nothing
@pytest.mark.parametrize("random_array", range(1,11), indirect=True)
def test_selection_sort(random_array):
    test_array = random_array
    print(f"\nTest Array: {test_array}",end='') #run with pytest -s 
    result1 = merge_sort(test_array)
    result2 = np.sort(test_array)
    assert  np.array_equal(result1, result2)