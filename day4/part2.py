import sys

samples = [["rgbrgbrgbr", 3],
            ["?rv", 2],
            ["o??v???y", 5],
            ["??bg?v??", 4],
            ["??b?????", 1],
            ["???", 1],
            ["rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16]
]

def minInstructions(line):
    for numInstructions in range(1, len(line) + 1):
        conflict = False
        # check to see if instructions match up
        for initialOffset in range(numInstructions):
            character = line[initialOffset]
            if conflict:
                break
            for offsetPlusMultiple in range(initialOffset, len(line), numInstructions):
                nextCharacter = line[offsetPlusMultiple]
                if(nextCharacter == "?"):
                    continue
                if(character == "?"):
                    character = nextCharacter
                    continue
                if(character != nextCharacter):
                    conflict = True
                    break
        if(not conflict):
            return numInstructions
    return -1
                


if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("No filename was supplied, so running test cases")
        for sample, expectedInstructions in samples:
            calculatedInstructions = minInstructions(sample)
            if(calculatedInstructions != expectedInstructions):
                print(f"Expected {expectedInstructions} but got {calculatedInstructions} for sequence {sample}")
    else:
        try:
            with open(sys.argv[1], 'r') as inputfile:
                lines = [line.strip() for line in inputfile.readlines()]
            line = "".join(lines)
            print(minInstructions(line))

        except:
            print(f"Error reading file: {sys.argv[1]}")
