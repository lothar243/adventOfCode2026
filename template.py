import sys

def main(filename):
    try:
        with open(filename, 'r') as inputfile:
            lines = [line.strip() for line in inputfile.readlines()]
    except:
        print(f"Error reading file: {filename}")

if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("Usage: supply the input filename when running this program as an argument")
        main("day1/sample.txt")
        exit()
    main(sys.argv[1])
