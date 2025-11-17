def main():
    from diamond import print_diamond

    try:
        n = int(input("Enter the height of the diamond: "))
        if n < 1:
            print("Please enter a positive integer.")
        else:
            print_diamond(n)
    except ValueError:
        print("Invalid input. Please enter a positive integer.")

if __name__ == "__main__":
    main()