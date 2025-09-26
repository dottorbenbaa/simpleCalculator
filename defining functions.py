
#def is a keyword that introduces a function definition
def fib(n): #write a fibonacci sequence up to n
    """Print a Finbonacci series up to n.""" #this is a string literal or documentation
    a, b = 0, 1
    while a < n :
        print(a, end = ' ')
        a, b = b, a+b
    print()

#now we call the function we just defined:
fib(2000)