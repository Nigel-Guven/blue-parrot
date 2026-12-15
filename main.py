
from objects.bird import Bird


def main():
    print("Welcome to the Bird Store!")
    # Create a bird object
    bird1 = Bird("Parrot", 150.00, "Brazil", 2, "Male")
    bird2 = Bird("Canary", 50.00, "Spain", 1, "Female")
    
    # Display bird details
    bird1.display_info()
    bird2.display_info()

if __name__ == "__main__":
    main()