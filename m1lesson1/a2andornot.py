# 1) Store values in `a`, `b`, and `c`.

# 2) Check if `a` is not equal to `b` using `!=` and print the result (True/False).

# 3) Check if `b` is not equal to `c` using `!=` and print the result (True/False).

# 4) Store two strings in `a` and `b`.

# 5) If `a` is not equal to `b`, print a message saying they are different.

# 6) Store new numeric values in `a` and `b`.

# 7) Check this condition: (a equals 1) is not the same as (b equals 5).
#    - If exactly one of these comparisons is True, the condition becomes True.
#    - If the condition is True, print "Hello".

# 8) Take an integer input from the user and store it in `a`.

# 9) Check if `a` is not divisible by 2 (remainder is not 0).
#    - If true, print that `a` is not an even number (it is odd).

a=4
b=5
c=6
if a != b:
    print("a is not equal to b:", a != b)
else:
    print("a is equal to b")
if b != c:
    print("b is not equal to c:",b != c)
else:
    print("b is equal to c")

a=int(input("rayaan"))

if a%2 == 0:
    print("a is even")
else:
    print("a is an odd number")



