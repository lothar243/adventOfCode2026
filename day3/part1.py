import sys

def countRectangles(lines):
    numRectangles = 0
    height = len(lines)
    width = len(lines[0])
    for left in range(width - 1):
        for top in range(height - 1):
            if(lines[top][left] != "#"):
                continue
            for right in range(left + 1, width):
                if(lines[top][right] != "#"):
                    continue
                for bottom in range(top + 1, height):
                    if(lines[bottom][left] == "#" and lines[bottom][right] == "#"):
                        numRectangles += 1
    return numRectangles

def countSquares(lines):
    numRectangles = 0
    height = len(lines)
    width = len(lines[0])
    for left in range(width - 1):
        for top in range(height - 1):
            if(lines[top][left] != "#"):
                continue
            maxSideLength = min(width - left - 1, height - top - 1)
            for sideLength in range(1, maxSideLength + 1):
                if(lines[top + sideLength][left] == "#" and 
                   lines[top][left + sideLength] == "#" and
                   lines[top + sideLength][left + sideLength] == "#"):
                    numRectangles += 1
    return numRectangles


if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("Running test case")
        from samples import samples
        for map, expectedCount in samples:
            map = map.split("\n")
            numSquares = countSquares(map)
            if(expectedCount != numSquares):
                print(f"Miscount: Found {numSquares} but expected {expectedCount}")
                print(map)
                print()
    else:
        try:
            with open(sys.argv[1], 'r') as inputfile:
                lines = [line.strip() for line in inputfile.readlines()]
            print(countSquares(lines))

        except:
            print(f"Error reading file: {sys.argv[1]}")
