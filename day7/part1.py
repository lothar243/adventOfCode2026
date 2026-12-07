import sys

def negateVector(vector):
    return [-vector[0], -vector[1]]

def calcCenter(vector1, vector2):
    return [(vector1[0] + vector2[0]) // 2, (vector1[1] + vector2[2]) // 2]

def calcSameDiff(vector1, center): #returns a point so that center is between returned value and vector1
    return [2 * center[0] - vector1[0], 2 * center[1] - vector1[1]]



class Position:
    def __init__(self, name):
        self.name = name
        self.coordinates = None
        self.relations = []
    def __repr__(self):
        return f"{self.name}-pos:{self.coordinates}-relations:{self.relations}"

class PositionContainer:
    def __init__(self):
        self.positions = {}
        self.knownList = set()

    def addPosition(self, instruction):
        broken = instruction.split()
        positionName = broken[0]
        position = self.get(positionName)
        if(broken[2] == 'at'):
            # instructionType = 'at'
            coordinates = [int(coord) for coord in broken[3].split(",")]
            position.coordinates = coordinates
            self.knownList.add(positionName)
        elif(broken[2] == 'between'):
            instructionType = 'between'
            otherFirst = self.get(broken[3])
            otherSecond = self.get(broken[5])
            position.relations.append(['between', otherFirst.name, otherSecond.name])
            otherFirst.relations.append(['sameDiff', otherSecond, position])
            otherSecond.relations.append(['sameDiff', otherFirst, position])
        else:
            instructionType = 'relative'
            other = self.get(broken[4])
            relativePosition = [int(coord) for coord in broken[2].split(',')]
            position.relations.append(['relative', other.name, relativePosition])
            other.relations.append(['relative', position.name, negateVector(relativePosition)])

    def get(self, name):
        if(name in self.positions):
            return self.positions[name]
        newPosition = Position(name)
        self.positions[name] = newPosition
        return newPosition

    def __repr__(self):
        output = [str(position) for name,position in self.positions.items()]
        return "\n".join(output)


    


if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("No filename was supplied - defaulting to sample.txt")
        filename = "day7/sample.txt"
    else:
        filename = sys.argv[1]

    with open(filename, 'r') as inputfile:
        lines = [line.strip() for line in inputfile.readlines() if len(line) > 0]

    container = PositionContainer()
    for line in lines:
        container.addPosition(line)
    target = container.positions['SHOVEL']
    researchQueue = [target.name]
    madeProgress = True
    while madeProgress:
        if(target.name in container.knownList):
            break
        madeProgress = False
        for positionName in researchQueue:
            position = container.get(positionName)
            # add all referred positions
            assert type(position) == Position
            for relation in position.relations:
                if(relation[0] == 'between'):
                    if(relation[1] in container.knownList and relation[2] in container.knownList):
                        position.coordinates = calcCenter()
                    if(relation[1] not in researchQueue):
                        researchQueue.append(relation[1])
                        madeProgress = True
                elif(relation[0] == 'sameDiff'):
                    pass
                elif(relation[0] == 'relative'):