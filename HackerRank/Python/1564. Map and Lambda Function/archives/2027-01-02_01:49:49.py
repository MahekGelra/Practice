cube = lambda x: x**3 # complete the lambda function 

def fibonacci(n):
    # return a list of fibonacci numbers
    f=[]
    a,b=0,1
    
    for i in range(n):
        f.append(a)
        a,b=b,a+b
    
    return f

