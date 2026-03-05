class Atm:
    def __init__(self):
        self.__balance=0
        self.menu()
        self.__pin=None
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
        
    def menu(self):
        while True:
            self.option=int(input(""" Please choose the appropriate options
                                    Press 1 for setting the pin
                                    Press 2 for Balance Inquiry
                                    Press 3 for Deposit
                                    Press 4 for withdrawl
                                    press 5 to exit"""))
            if self.option==1:
                self.create_pin()
            elif self.option==2:
                self.check_balance()
            elif self.option==3:
                self.deposit()
            elif self.option==4:
                self.withdraw()
            else:
                print("bye")
                break
    
    def create_pin(self):
        self.__pin=int(input("Enter your pin"))
    
    def check_balance(self):
        print(self.__balance)

    def deposit(self):
        amount=int(input("Enter your amount"))
        self.__balance=self.__balance+amount

    def withdraw(self):
        amount=int(input("Enter your amount"))
        pin=int(input("Enter your pin"))
        if self.__pin==pin:
            self.__balance=self.__balance-amount
        else:
            print("check your pin")



    