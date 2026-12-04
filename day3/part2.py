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

def insideRange(point, left, right, top, bottom):
    return left <= point[0] <= right and top <= point[1] <= bottom

def countSquares(lines):
    numSquares = 0
    height = len(lines)
    width = len(lines[0])
    for left in range(width - 1):
        for top in range(height - 1):
            if(lines[top][left] != "#"):
                continue
            # proceed in a clockwise direction around the square
            # in order to prevent double counting, the next vertex must be to the right and possibly below the first point
            for deltaX in range(1, width - left):
                for deltaY in range(0, height - top):
                    point1 = (left, top)
                    point2 = (left + deltaX, top + deltaY)
                    point3 = (point2[0] - deltaY, point2[1] + deltaX)
                    point4 = (left - deltaY, top + deltaX)
                    #point1 and point2 are inside the grid by design, but the others might be outside
                    if not insideRange(point3, 0, width - 1, 0, height - 1) or not insideRange(point4, 0, width - 1, 0, height - 1):
                        continue
                    if (lines[point2[1]][point2[0]] == "#" and
                        lines[point3[1]][point3[0]] == "#" and
                        lines[point4[1]][point4[0]] == "#"):
                        numSquares += 1

    return numSquares


if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("Running test case")
        from samples2 import samples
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
