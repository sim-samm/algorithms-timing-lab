# Simeon Sammmons
# CS350
# Dynamic Programming HW
# 11/27/24

'''
This file is used to implement a function that findes longest palindromic substring using an
iterative approach. The longest palindrome function relies on another function to check for a
palindrome. It uses an iterative approach to check the ends and work its way in.
'''

#Returns if a string is a palindrome
#Arg: a string. Returns: True/False
def is_pali(test_str: str) -> bool:
    last = len(test_str) - 1 #last index of input
    i = 0 #index
    while i < last - i:
        if test_str[i] != test_str[last - i]: #not a palindrome
            return False
        i += 1
    return True #is a palindrome


#Returns the length of the longest palindromic substring
#Arg: string to test. Returns: length of longest palindrome
def longest_pali(test_str: str) -> int:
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


#Testing
if __name__ == "__main__":
    again = True
    while again:
        test = input("Enter a string to test: ")   
        length = longest_pali(test)
        print(f"Longest palindrome: {length}")
        answer = input("Run again (y/n): ")
        if answer == 'n':
            again = False
