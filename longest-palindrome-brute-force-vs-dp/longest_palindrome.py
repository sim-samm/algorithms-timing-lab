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


class Palindrome:
    def __init__(self, a_string: str):
        self.s = a_string
        self.length = len(a_string)
        self.memo = np.zeros((self.length, self.length), dtype=int)
        
    

    #Determines the length of the longest palindrome recursively
    def pal_rec(self) -> int:
        #Base Case: One Char 
        for i in range(0, self.length):
            self.memo[i,i] = 1
        
        #Base Case: Two Chars
        for i in range(1, self.length-1):
            if self.s[i] == self.s[i+1]:
                self.memo[i, i+1] = 1
        
        for i in range(3, self.length):
        


        while not self.memo[left, right] and left < right:
            left += 1
            right -= 1
        return 1 if left > right else right - left + 1
    


    #Process string while filling memo table. Args: left and right indices
    def _pal_rec(self, left: int, right: int):
        #Base Cases
        if left > right: 
            return
        if left == right: 
            self.memo[left, right] = 1
            return

        #Process String
        if self.s[left] == self.s[right]:
            self.memo[left, right] = 1
            self._pal_rec(left+1, right)
            self._pal_rec(left, right-1)
            self._pal_rec(left+1, right-1)
        else:
            self._pal_rec(left+1, right)
            self._pal_rec(left, right-1)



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
