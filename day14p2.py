print("day 14 of python")
def  dsa():
    print("data structure and algorithms")

dsa()


def table(size):
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            product = i * j
            print("",product,end=" " )
        print()

table(5)


def star_pattern(n):
    for i in range(1, n + 1):
        print('*' * i)
        
star_pattern(5)
print()

def star_reverse(n):
    for i in range(n,0,-1):
        print('*' *i)

star_reverse(5)

def right_aligned_reversed_star_pattern(n):
    for i in range(n):
        for j in range(i):
            print(' ', end='')       # Print spaces
        for k in range(n - i):
            print('*', end='')       # Print stars
        print()  # Move to next line

right_aligned_reversed_star_pattern(5)
"""
def right_alinged_star(n):
    for i in range(n):
        for j in range(i):
            print('',end="")
            for k in range(1,n+1):
                print('*'*n,end='')
                print()
right_alinged_star(5)
"""
x= lambda a:a+10
print(x(5))



x= lambda a,b,c:a+b+c
print(x(5,6,7))


#cube of any number 
cube = lambda  a: a*a*a
print(cube(435))

#square 
sq = lambda a:a*a
print(sq(56))


#
def mf(food):
    for x in food:
        print(x)

fruits =["apple","banana","cherry"]

mf(fruits)

#returns values
def nf(z):
    return z*z
print(nf(4))








