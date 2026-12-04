import sys

mapping = {'r': 0, 'o': 1, 'y': 2, 'g':3, 'b':4, 'v': 5}
instructionCount = [0] * 6

def main(line: str):
    sum = 0
    currentPosition = 0
    numInstructionsLeft = 0
    for char in line: # keep track of all remaining instructions
        charVal = mapping[char]
        instructionCount[charVal] += 1
        numInstructionsLeft += 1

    totalDistance = 0
    while numInstructionsLeft > 0:
        print(instructionCount)
        if(instructionCount[currentPosition] > 0):
            totalDistance += 6
            instructionCount[currentPosition] -= 1
            numInstructionsLeft -= 1
        else: # backing up
            currentPosition = (currentPosition - 1) % 6 
            totalDistance -= 1

    print(totalDistance)
    

if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("Usage: supply the input filename when running this program as an argument")
        main("vrvbvg")
        main("groovyyoyo")
        main("roygbvroygbvroygbv")
        exit()
    else:
        try:
            with open(sys.argv[1], 'r') as inputfile:
                line = inputfile.read().strip()
            main(line)
        except:
            print(f"Error reading file: {sys.argv[1]}")
            exit()
