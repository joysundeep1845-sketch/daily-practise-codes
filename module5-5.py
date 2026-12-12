Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #complex
>>> complex(7)
(7+0j)
>>> complex(2+9j)
(2+9j)
>>> complex("hi")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    complex("hi")
ValueError: complex() arg is a malformed string
>>> complex(5.6)
(5.6+0j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
