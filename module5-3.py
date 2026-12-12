Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #float
>>> float(7)
7.0
>>> float(3.4)
3.4
>>> float("hello")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    float("hello")
ValueError: could not convert string to float: 'hello'
>>> float(4.8J)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    float(4.8J)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float("true")
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    float("true")
ValueError: could not convert string to float: 'true'
>>> float(True)
1.0
>>> float(False)
0.0
