
def main():
    print("Welcome to the Bird Store!")
    # Create a bird object
    bird1 = Bird("Parrot", 150, "Brazil")
    bird2 = Bird("Canary", 50, "Spain")
    
    # Display bird details
    print(f"Species: {bird1.species}, Price: ${bird1.price}, Country of Origin: {bird1.country_of_origin}")
    print(f"Species: {bird2.species}, Price: ${bird2.price}, Country of Origin: {bird2.country_of_origin}")

if __name__ == "__main__":
    main()