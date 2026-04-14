def optellen(a,b):
    return a+b

def aftrekken(a,b):
    return a-b

def vermenigvuldigen(a,b):
    return a*b

def delen(a,b):
    if b ==0 : 
        raise ValueError("delen door nul is niet toegestaan")
    else:
        return a/b