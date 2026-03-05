class Fraction:
    def __init__(self,n,d):
        self.num=n
        self.dem=d
    
    def __str__(self):
    #this will help you to show the object when you enter print()
    # without this it will show the object location(ID)
        return f"{self.num}/{self.dem}"
    
    def __add__(self,other):
    #this will help you to add the two fraction number and it will be 
    #triggered when you "+" sign in your code, without this it will throw error
        num=self.dem*other.num+other.dem*self.num
        dem=self.dem*other.dem
        return f"{num}/{dem}"
    
    def __sub__(self,other):
    #this will help you to add the two fraction number and it will be 
    #triggered when you "-" sign in your code, without this it will throw error
        num=other.dem*self.num-self.dem*other.num
        dem=self.dem*other.dem
        return f"{num}/{dem}"
    
    def __mul__(self,other):
    #this will help you to add the two fraction number and it will be 
    #triggered when you "-" sign in your code, without this it will throw error
        num=self.num*other.num
        dem=self.dem*other.dem
        return f"{num}/{dem}"
    
    def __truediv__(self,other):
    #this will help you to add the two fraction number and it will be 
    #triggered when you "-" sign in your code, without this it will throw error
        num=self.num*other.dem
        dem=self.dem*other.dem
        return f"{num}/{dem}"