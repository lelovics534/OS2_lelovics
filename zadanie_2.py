#!/usr/bin/env python3

def myevald(f, d):
    if type(f) == int or type(f) == float:
        return f

    if type(f) == str:
        return d[f]   

    if type(f) == list:
        op = f[0]
        left = f[1]
        right = f[2]


        a = myevald(left, d)
        b = myevald(right, d)

       
        if op == '+':
            return a + b
        if op == '-':
            return a - b
        if op == '*':
            return a * b
        if op == '/':
            return a / b

def  myderive(f, var):
    if type(f) == int or type(f) == float:
        return 0

    if type(f) == str:
        if f == var:
            return 1
        else:
            return 0

    op = f[0]
    left = f[1]
    right = f[2]


    dleft = myderive(left, var)
    dright = myderive(right,var)

    if op == '+':
        return ['+', dleft, dright]
    if op == '-':
        return ['-',dleft, dright]
    if op == '*':
        return ['+', ['*', dleft, right],['*', left, dright]]
    if op == '/':
        return ['/', ['-', ['*', dleft, right], ['*', left, dright]],['*', right, right]]


if __name__ == "__main__":
    print(myderive('x', 'x'))
    print(myderive(['*',2,'x'],'x'))
    print(myderive(['/','x','y'], 'y'))
