from test_authentication import test_authentication
from test_calculator import test_calculator
from test_reviews import test_reviews


def main():
    print("Starting Authentication Tests")
    test_authentication()

    print("Starting Calculator Tests")
    test_calculator()

    print("Starting Review Tests")
    test_reviews()

    print("All tests passed!")


if __name__ == "__main__":
    main()