import sys

def main(lines):
    pass

if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("No filename was supplied, so running test cases")
        main("")
    else:
        try:
            with open(sys.argv[1], 'r') as inputfile:
                lines = [line.strip() for line in inputfile.readlines()]
            main(lines)

        except:
            print(f"Error reading file: {sys.argv[1]}")
