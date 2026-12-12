Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatypes
a=7
type(a)
<class 'int'>
b=8.9
tpe(b)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    tpe(b)
NameError: name 'tpe' is not defined. Did you mean: 'type'?
type(b)
<class 'float'>
c='python'
type(c)
<class 'str'>
d="codegnan"
type(d)
<class 'str'>
e='''codegnan'''
type(e)
<class 'str'>
f=4+9j
type(f)
<class 'complex'>
g=3j+8
type(j)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    type(j)
NameError: name 'j' is not defined
>>> type(g)
<class 'complex'>
>>> f=2j
>>> type(f)
<class 'complex'>
>>> x=3+8i
SyntaxError: invalid decimal literal
>>> y=j
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    y=j
NameError: name 'j' is not defined
>>> y="j"
>>> type(y)
<class 'str'>
>>> z=True
>>> type(Z)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    type(Z)
NameError: name 'Z' is not defined. Did you mean: 'z'?
>>> type(z)
<class 'bool'>
>>> x=False
>>> type(x)
<class 'bool'>
>>> y=true
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    y=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> y=True
>>> type(y)
<class 'bool'>
