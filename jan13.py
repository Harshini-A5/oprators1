Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#operators
'''1.Arithemetic operators-> +,-,*,/(integerdivision,//(floatdivision),%,**
Assignment operators-> +=,-=,*=,//=,/=,%=,**=
Comparision operator-><,>,<=,>=,!=,==
Logical operator-> and,or,not
Identity operator-> is,is not
Membership operator-> in,not in
Bitwise operator-> &,|,~,^,<<,>>'''
'1.Arithemetic operators-> +,-,*,/(integerdivision,//(floatdivision),%,**\nAssignment operators-> +=,-=,*=,//=,/=,%=,**=\nComparision operator-><,>,<=,>=,!=,==\nLogical operator-> and,or,not\nIdentity operator-> is,is not\nMembership operator-> in,not in\nBitwise operator-> &,|,~,^,<<,>>'

#Arithemetic operators
a=10
b=20
print(a+b)
30
print(a-b)
-10
print(a*b)
200
print(a//b)#integer division
0
print(a/b)#floatdivision
0.5
print(a%b)#modulardivision
10
print(a**b)
100000000000000000000

#Assignment operators
a=3
b=5
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
8
a-=2
a
6
a*=3
a
18
a//=2
a
9
a/=3
a
3.0
a%=2
a
1.0
a**=4
a
1.0
a**=2
a
1.0
b+=3
b
8
b-+4
4
b*=4
b
32
b//=4
b
8
b/=2
b
4.0
b**=5
b
1024.0

#Comparision operator
a=3
b=4
a<b
True
a>b
False
a<=
SyntaxError: invalid syntax
a<=b
True
a>=b
False
!=b
SyntaxError: invalid syntax
a!=b
True
a==b
False


#Logical operators
a=3
b=2
a<b and b>a
False
a=3
b=9
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b>a
True
a<=b or b>=a
True
a!=b or a==b
True
a<b not b>a
SyntaxError: invalid syntax
a not b
SyntaxError: invalid syntax
not True
False
not False
True

#Identity operator
a=4
if type(a) is int:
    print("it is true")

    
it is true
if type(a) is not str:
    print("it is integer")

    
it is integer
if type(a) is str:
    print("false")

    
if type(a) is not str:
    print("yes it is not a string")

    
yes it is not a string

#Membership operator
a=2,3,4,5,6,7,8,9,10
if 10 in a:
    print("yes there")

    
yes there
if 20 not in a:
    print("20")

    
20
if 20 in a:
...     print("20")
... 
...     
>>> if 10 not in a:
...     pass
... else :
...     print("oops!")
... 
...     
oops!
>>> 
>>> 
>>> #Bitwise operator
>>> a=[1,2,3,4,5,6,7,8,9]
>>> a=[1,2,3,4,5,6,7,8,9]
>>> a
[1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> a=1,2,3,4,5,6
>>> a
(1, 2, 3, 4, 5, 6)
>>> a&b
Traceback (most recent call last):
  File "<pyshell#122>", line 1, in <module>
    a&b
TypeError: unsupported operand type(s) for &: 'tuple' and 'int'
>>> a=5
>>> 
>>> 
>>> 
>>> #Example with string
>>> a="python","java","c"
>>> if "python" in a:
...     print("true")
... 
...     
true
>>> if "s" not in a:
...     print("no")
... 
...     
no
>>> if type(a) is not int:
...     print("str")
... 
...     
str
