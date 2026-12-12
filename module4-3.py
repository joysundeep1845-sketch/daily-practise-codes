Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a,b,c=2,3,4
>>> print(a,b,c)
2 3 4
>>> a=4,b=9
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> a=4;b=9
>>> print(a+b)
13
>>> a,b,c=2,3,4,5,6,7,8,9
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a,b,c=2,3,4,5,6,7,8,9
ValueError: too many values to unpack (expected 3)
>>> a,b,c=10
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a,b,c=10
TypeError: cannot unpack non-iterable int object
>>> a=b=c=10
>>> print(a,b,c)
10 10 10
>>> a,b,c=(10,20,30)
>>> print(a,b,c)
10 20 30
