class Cake:
    def __init__(self, flavor, size):          
        self.flavor = flavor                   
        self.size = size                      

    def show_info(self):                        
        print(f"{self.size} {self.flavor} cake")

class DecoratedCake(Cake):
    def __init__(self, flavor, size, topping):   
        super().__init__(flavor, size)           
        self.__topping = topping                 

    def show_info(self):                         
        print(f"{self.size} {self.flavor} cake with {self.__topping} topping")


cake1 = Cake("chocolate", "large")
cake2 = DecoratedCake("strawberry", "medium", "whipped cream")

cake1.show_info()   
cake2.show_info()   
