Python 3.14.6 (v3.14.6:c63aec69bd5, Jun 10 2026, 08:07:54) [Clang 21.0.0 (clang-2100.1.1.101)] on darwin
Enter "help" below or click "Help" above for more information.
>>> # Module 6 Assignment
... # Name: LaShanti Bowen
... # Purpose: Use a for loop to determine whether each number
... # in a list is even or odd.
... 
... # List of 15 numbers
... numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
... 
... # Loop through each number in the list
... for number in numbers:
...     # Check if the number is even
...     if number % 2 == 0:
...         print(str(number) + " is even")
...     else:
