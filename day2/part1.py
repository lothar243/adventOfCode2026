import sys

mapping = {'r': 0, 'o': 1, 'y': 2, 'g':3, 'b':4, 'v': 5}

def main(line: str):
    sum = 0
    currentPosition = 0
    for char in line:
        charVal = mapping[char]
        sum += (charVal - currentPosition - 1) % 6 + 1
        currentPosition = charVal
    print(line + " has a total distance of " + str(sum))

if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("Usage: supply the input filename when running this program as an argument")
        main("roygbv")
        main("vbgyor")
        main("vvvvvv")
        exit()
    else:
        try:
            with open(sys.argv[1], 'r') as inputfile:
                line = inputfile.read().strip()
            main(line)
        except:
            print(f"Error reading file: {sys.argv[1]}")
            exit()
