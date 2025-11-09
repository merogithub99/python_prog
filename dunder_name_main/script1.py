# if __name__==__main__ : (this script can be imported OR run standalone)
# Functions and classes in this module can be reused without the main block of code executing
# Good practice (Code is modular,
#  helps readablitly,
#  leaves no global variables,
#  avoid unintended execution)

# Ex. library = import library for functionality
# when running library directly display a help page


def fav_food(food):
    print(f"Your fav food is {food}")


def main():
    print("This is script 1")
    fav_food("mango")
    print("bye!")


if __name__ == "__main__":
    main()
