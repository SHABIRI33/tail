import sys
from collections import deque

def tail(filename, n=10):
    try:
        with open(filename, 'r') as file:
            last_lines = deque(file, maxlen=n)
        for line in last_lines:
            print(line, end='')
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python tail.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    tail(filename)

if __name__ == "__main__":
    main()
