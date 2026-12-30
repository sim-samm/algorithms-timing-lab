import numpy as np

'''
To compile and run: 
1. Install the latest version of python
2. pip install numpy
3. Run the program using command python longest_palindrome.py
'''

# Simeon Sammmons
# CS350
# Dynamic Programming HW
# 11/27/24

'''
This file is used to implement a function that findes longest palindromic substring using an
iterative approach. The longest palindrome function relies on another function to check for a
palindrome. It uses an iterative approach to check the ends and work its way in. 

For comparison a recursive version of finding longest palindrome was implemented using a 
memo table to prevent back tracking. It utilizes a class to store the memo and longest length
for processing. Base cases are iteratively and palindromes are found recursively. 
'''

#Determines if a string is a palindrome
#Arg: a string. Returns: True/False
def is_pali(test_str: str) -> bool:
    last = len(test_str) - 1 #last index of input
    result = True #track if palindrome
    i = 0 #index
    while i < last - i:
        if test_str[i] != test_str[last - i]: #not a palindrome
            result = False
        i += 1
    return result 


#Determines the length of the longest palindromic substring iteratively
#Arg: string to test. Returns: length of longest palindrome
def pal_iter(test_str: str) -> int:
    maxlen = 0                  #longest length
    pali_len = 0                #palindrome length
    end = len(test_str)+1       #end of input string

    #Start with longest substring, then process smaller
    for i in range(0, end):
        for j in range(i+1, end):
            if is_pali(test_str[i:j]):
                pali_len = j - i
                if pali_len > maxlen:
                    maxlen = pali_len
    return maxlen



#Implement recursive memoized longest palindrome function
class Palindrome:
    def __init__(self, a_string: str):
        self.s = a_string #the input string
        self.length = len(a_string) #length of input string
        self.longest = 1 #longest palindrome
        self.memo = np.zeros((self.length, self.length), dtype=int) #matrix memo table
        
    

    #Determines the length of the longest palindrome recursively
    def find_longest(self) -> int:
        # self.mark_base_cases() # 1 & 2 letter palindromes
        # if self.length > 2:
        #     self.find_palis(0, 2) # 3 or more letter palindromes
        self.dyn_find_palis()
        return self.longest



    #Marks one and two letter palindromes in memo matrix table
    def mark_base_cases(self):
        for i in range(0, self.length):
            #One letter palindromes
            self.memo[i, i] = 1             
            #Two letter palindromes
            if i+1 < self.length and self.s[i] == self.s[i+1]: 
                self.memo[i, i+1] = 1       
                self.longest = 2



    # Process string while filling memo table for strings larger than 2 chars 
    # Args: left and right indices, starting at indices 0 and 2 (first and third)
    # Updates the stored the length of the longest palindrome found
    def find_palis(self, left: int, right: int): 
        #Reached end of string
        if left < 0 or right > self.length - 1:
            return

        #Process Palindrome and Fill Memo
        if self.s[left] == self.s[right] and self.memo[left+1, right-1]: 
            self.memo[left, right] += 1 #mark table
            self.find_palis(left-1, right+1) #expand window
            self.longest = max(self.longest, (right - left + 1)) #update longest

        # Slide Window at Base Case
        if right - left == 2: 
            if self.memo[left+1, right]: 
                self.find_palis(left, right+1) #even length palindrome case
            self.find_palis(left+1, right+1)   #odd length palindrome case
    


    def dyn_find_palis(self):
        #Mark base case palindromes
        for i in range(0, self.length):
            #One letter palindromes (odd case)
            self.memo[i, i] = 1             
            #Two letter palindromes (even case)
            if i+1 < self.length and self.s[i] == self.s[i+1]: 
                self.memo[i, i+1] = 1       
                self.longest = 2

        #Slide window over all base cases
        for middle in range(1, self.length-1):
            #Adjust window size for odd and even base cases
            for left, right in [(middle-1, middle+1), (middle-1, middle+2)]:
                #Mark Palindromes
                while left >= 0 and right < self.length:
                    if self.memo[left+1, right-1] and self.s[left] == self.s[right]:
                        self.memo[left, right] += 1  #mark 
                        self.longest = max(self.longest, right - left + 1)  # update longest 
                        #Expand Window
                        left -= 1  
                        right += 1 
                    else:
                        break



#Testing
if __name__ == "__main__":
    #Prompt for which algorithm to run
    choice = 1
    while choice != 0:
        print("Finding Longest Palindromic Substring Algorithms")
        print("1. Brute Force Iterative\n2. Dynamic Program\n0. Quit")
        choice = int(input("Enter an option's number: "))

        #Run Iterative Algorithm
        if choice == 1:
            again = True
            while again:
                test = input("Enter a string to test: ")   
                length = pal_iter(test)
                print(f"Longest palindrome: {length}")
                answer = input("Run again (y/n): ")
                if answer == 'n':
                    again = False

        #Run Dynamic Program
        elif choice == 2:
            again = True
            while again:
                test = input("Enter a string to test: ")   
                pali = Palindrome(test)
                length = pali.find_longest()
                print(f"Longest palindrome: {length}")
                answer = input("Run again (y/n): ")
                if answer == 'n':
                    again = False
