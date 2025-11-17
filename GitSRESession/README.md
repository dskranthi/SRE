# Diamond Pattern Generator

This project implements a diamond pattern generator in Python. It consists of a main program that prompts the user for the height of the diamond and a function that generates and prints the diamond pattern.

## Project Structure

```
GitSRESession
├── src
│   ├── diamond.py
│   └── main.py
├── tests
│   └── test_diamond.py
├── requirements.txt
└── README.md
```

## Files

- **src/diamond.py**: Contains the `print_diamond(n)` function that generates and prints a diamond pattern of height `n`.
- **src/main.py**: The entry point of the program that imports the `print_diamond` function and prompts the user for input.
- **tests/test_diamond.py**: Contains unit tests for the `print_diamond` function to ensure correct output for various heights.
- **requirements.txt**: Lists the dependencies required for the project.

## Usage

1. Clone the repository or download the project files.
2. Navigate to the `src` directory.
3. Run the main program using Python:

   ```
   python main.py
   ```

4. Enter the desired height of the diamond when prompted.

## Example Output

For a height of 5, the output will be:

```
    *
   ***
  *****
 *******
*********
```

## Testing

To run the tests, ensure you have the required testing libraries installed (listed in `requirements.txt`), and execute the test file:

```
python -m unittest tests/test_diamond.py
```

## License

This project is open-source and available for modification and distribution.