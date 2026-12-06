import sys

if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("No filename was supplied - defaulting to sample.txt")
        filename = "day1/sample.txt"
    else:
        filename = sys.argv[1]

    with open(filename, 'r') as inputfile:
        lines = [line.strip() for line in inputfile.readlines() if len(line) > 0]