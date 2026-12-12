Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> if=10
SyntaxError: invalid syntax
>>> elif=10
SyntaxError: invalid syntax
>>> 
>>> b=10
>>> print(b)
10
>>> del a
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    del a
NameError: name 'a' is not defined
>>> del b
>>> print(b)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    print(b)
NameError: name 'b' is not defined
>>> c=20
>>> print(c)
20
>>> x=100
>>> print(x)
100
>>> print(X)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    print(X)
NameError: name 'X' is not defined. Did you mean: 'x'?
>>> z=50
>>> print(z)
50
>>> a=3
>>> b=4
>>> print(a+b)
7
>>> print(a,b)
3 4
>>> 8=30
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> a8=30
>>> print(a8)
30
>>> 9b=10
SyntaxError: invalid decimal literal
