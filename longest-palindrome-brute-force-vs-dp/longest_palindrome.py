import numpy as np

# Simeon Sammmons
# CS350
# Dynamic Programming HW
# 11/27/24

'''
This file is used to implement a function that findes longest palindromic substring using an
iterative approach. The longest palindrome function relies on another function to check for a
palindrome. It uses an iterative approach to check the ends and work its way in. 

For comparison an recursive version of finding longest palindrome was implemented using a 
memo table to prevent back tracking. 
'''

#Determines if a string is a palindrome
#Arg: a string. Returns: True/False
def is_pali(test_str: str) -> bool:
    last = len(test_str) - 1 #last index of input
    i = 0 #index
    while i < last - i:
        if test_str[i] != test_str[last - i]: #not a palindrome
            return False
        i += 1
    return True #is a palindrome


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
        self.s = a_string
        self.length = len(a_string)
        self.memo = np.zeros((self.length, self.length), dtype=int) #matrix memo table
        
    

    #Determines the length of the longest palindrome recursively
    def pal_rec(self) -> int:
        #Setup recursive call
        left = 0
        right = self.length-1
        # self.mark_base_cases(left, right)
        self.find_palis(left, right)

        #Find Longest in Memo --------> Needs Work
        while not self.memo[left, right]:
            if self.memo[left+1, right]: 
                left += 1
                break
            if self.memo[left, right-1]: 
                right -= 1
                break
            left += 1
            right -= 1
        return 1 if left > right else right - left + 1


    #Marks one and two letter palindromes in memo matrix table
    def mark_base_cases(self, left: int, right: int):
        #Base Cases
        if left+1 < self.length and self.s[left] == self.s[left+1]: 
            self.memo[left, left+1] = 1 #two letter palindromes:
        if left == right: 
            self.memo[left, right] = 1 #one letter palindromes
            return

        #Mark Base Cases
        for i in range(0, self.length):
            self.mark_base_cases(i, i) 



    #Process string while filling memo table. Args: left and right indices
    def find_palis(self, left: int, right: int):
        #String Processed Base Case
        if left == self.length - 1: 
            return
        #One letter Base Case
        self.memo[left, left] = 1 
        #Two Letter Base Case
        if self.s[left] == self.s[left+1]: 
            self.memo[left, left+1] = 1 
        
        #Process Base Cases
        self.find_palis(left+1, right-1)

        #Left is now on right end - 1, right is now on left end + 1

        #Check for Palindrome and Memo Matrix Table
        if self.s[left-1] == self.s[right+1] and self.memo[right, left]: 
            self.memo[right, left] = 1



#Testing
if __name__ == "__main__":
    again = True
    while again:
        test = input("Enter a string to test: ")   
        # length = pal_iter(test)
        pali = Palindrome(test)
        length = pali.pal_rec()
        print(f"Longest palindrome: {length}")
        answer = input("Run again (y/n): ")
        if answer == 'n':
            again = False
