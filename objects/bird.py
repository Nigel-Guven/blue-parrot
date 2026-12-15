
class Bird:
    def __init__(self, species, price, country_of_origin, age, gender):
        self.species = species
        self.price = price
        self.country_of_origin = country_of_origin
        self.age = age
        self.gender = gender
        
        
    def display_info(self):
        print(f"Species: {self.species}")
        print(f"Price: €{self.price:.2f}")
        print(f"Origin: {self.country_of_origin}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        
    def display_bird_price(self):
        print(f"The price of the {self.species} is: €{self.price:.2f}")
    