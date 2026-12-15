
from objects.bird import Bird
from app.csv_reader import read_csv

birds = read_csv("data/birds.csv")
cages = read_csv("data/cages.csv")


def main():
    print("Welcome to the Bird Store!")
    # Display bird details
    print(birds)

if __name__ == "__main__":
    main()