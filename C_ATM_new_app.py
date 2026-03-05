class Atm:
    code ='+91'
    __counter=1
    def __init__(self):
        self.__balance=0
        #self.menu()
        self.__pin=None
        self.sno=Atm.__counter
        Atm.__counter =self.sno+1
        print(id(self))
    
    """
    Why Self:
    1)since object of class should not interact with each other until called explicitly.
    so self keyword says, its referring to the object being created
    2)with in class methods does not interact directly"""


    # We want user to see their pin and set as well so we need to create getter and setter function

    def get_pin(self):
        print(self.__pin)

    def set_pin(self,new_pin):
        #however it can be directly imputed as obj._class.__attr then why are we using setter 
        #reason is if we want to have a constraint like , pin should be string which can be checked here
        if type(new_pin)==str:
            self.__pin=new_pin

    @staticmethod
    def country_code():
        print(Atm.code)
        