import sys

def manhattanDistance(coord1, coord2):
    return abs(coord1[0] - coord2[0]) + abs(coord1[1] - coord2[1])

class Node:
    def __init__(self, name):
        self.name = name
        self.adjacent = []
        self.nodeDistances = {}

    def addAdjacency(self, other):
        if other not in self.adjacent:
            self.adjacent.append(other)
        if self not in other.adjacent:
            other.adjacent.append(self)

    def __repr__(self):
        adjacentNames = [other.name for other in self.adjacent]
        return self.name + ":" + str(adjacentNames)

    def markDistances(self):
        "Marks the distance to this node on all connected nodes, and vice versa"
        neighborMap = {}
        travelQueue = [NodeDistance(self, 0)]
        maxDistance = 0
        farthestNode = self
        while len(travelQueue) != 0:
            nd = travelQueue.pop(0)
            node, distance = nd.unpack()
            if(node.name not in neighborMap): # we haven't visited this node yet
                if(distance > maxDistance):
                    maxDistance = distance
                    farthestNode = node
                self.nodeDistances[node.name] = nd
                node.nodeDistances[self.name] = NodeDistance(self, distance)
                neighborMap[node.name] = NodeDistance(node, distance)
                for neighbor in node.adjacent:
                    travelQueue.append(NodeDistance(neighbor, distance + 1))
        return maxDistance, farthestNode
        
            
                

class NodeDistance:
    def __init__(self, node, distance):
        self.node = node
        self.distance = distance

    def unpack(self):
        return self.node, self.distance

    def __repr__(self):
        return f"{self.node.name}, d={self.distance}"

class Net:
    def __init__(self):
        self.nodes = {}

    def get(self, nodeName):
        if nodeName in self.nodes:
            return self.nodes[nodeName]
        else:
            newNode = Node(nodeName)
            self.nodes[nodeName] = newNode
            return newNode

    def getCorners(self):
        "Returns the nodes that have exactly two neighbors"
        output = []
        for node in self.nodes.values():
            if(len(node.adjacent) == 2):
                output.append(node)
        return output


if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("No filename was supplied - defaulting to sample.txt")
        filename = "day6/sample.txt"
    else:
        filename = sys.argv[1]

    with open(filename, 'r') as inputfile:
        lines = [line.strip() for line in inputfile.readlines() if len(line) > 0]

    net = Net()
    for line in lines:
        firstName, others = line.split("-")
        firstNode = net.get(firstName)
        otherNodes = [net.get(otherName) for otherName in others.split(",")]
        for otherNode in otherNodes:
            firstNode.addAdjacency(otherNode)
    corners = net.getCorners()
    # I need to figure out which of these are the top two corners
    # Note, the example demonstrates that these coordinates are (y, x) instead of (x, y) used in math
    if(filename == "input.txt"):
        id1Coords = (47,30)
        id2Coords = (29,59)
        id3Coords = (56,35)
        targetNodeName = "2026"
        # The distance from top left to 1 should be 11 less than the distance to 2
    else:
        id1Coords = (11,20)
        id2Coords = (10,22)
        id3Coords = (12,20)
        targetNodeName = "5"
    topLeft1vs2ExpectedDifference = manhattanDistance((0, 0), id1Coords) - manhattanDistance((0,0), id2Coords)
    topLeft2vs3ExpectedDifference = manhattanDistance((0, 0), id2Coords) - manhattanDistance((0,0), id3Coords)
    topRight1vs2ExpectedDifference = manhattanDistance((0, 99999), id1Coords) - manhattanDistance((0, 99999), id2Coords)
    topRight2vs3ExpectedDifference = manhattanDistance((0, 99999), id2Coords) - manhattanDistance((0, 99999), id3Coords)
    
    for corner in corners:
        maxDistance, _ = corner.markDistances()
    gridWidth = maxDistance // 2
    for i in range(4):
        firstCorner = corners[i]
        distanceDifference1vs2 = firstCorner.nodeDistances["1"].distance - firstCorner.nodeDistances["2"].distance
        distanceDifference2vs3 = firstCorner.nodeDistances["2"].distance - firstCorner.nodeDistances["3"].distance
        # print(distanceDifference1vs2)
        # print(topLeft1vs2ExpectedDifference)
        # print(distanceDifference2vs3)
        # print(topLeft2vs3ExpectedDifference)
        if( distanceDifference1vs2 != topLeft1vs2ExpectedDifference or distanceDifference2vs3 != topLeft2vs3ExpectedDifference):
            continue
        topLeft = firstCorner
        corners.pop(i)
        break
        # print(f"Top left is: {firstCorner.name}")
    for i in range(3):
        secondCorner = corners[i]
        distanceDifference1vs2 = secondCorner.nodeDistances["1"].distance - secondCorner.nodeDistances["2"].distance
        distanceDifference2vs3 = secondCorner.nodeDistances["2"].distance - secondCorner.nodeDistances["3"].distance
        if( distanceDifference1vs2 != topRight1vs2ExpectedDifference or distanceDifference2vs3 != topRight2vs3ExpectedDifference):
            continue
        # print(f"Top right is: {secondCorner.name}")
        topRight = secondCorner
        corners.pop(i)
        break
    if(topLeft.nodeDistances[corners[0].name].distance == gridWidth):
        bottomLeft = corners[0]
        bottomRight = corners[1]
    else:
        bottomLeft = corners[1]
        bottomRight = corners[0]

    print(topLeft.name, topRight.name, bottomLeft.name, bottomRight.name)
    # I have all the corners, so now I need to figure out their coordinates
    # The sum of the distances from a point to the top corners would be the grid width plus twice the vertical change
    # quick reminder that the roles of y's and x's are swapped from the description
    deltaX = (topLeft.nodeDistances["1"].distance + topRight.nodeDistances["1"].distance - gridWidth) // 2
    deltaY = (topLeft.nodeDistances["1"].distance + bottomLeft.nodeDistances["1"].distance - gridWidth) // 2
    print(deltaX, deltaY)
    topLeft.coordinates = (id1Coords[0] - deltaX, id1Coords[1] - deltaY)
    print(topLeft.coordinates)
        
    # Now use a similar technique to calculate the coordinates of the target node
    deltaX = (topLeft.nodeDistances[targetNodeName].distance + topRight.nodeDistances[targetNodeName].distance - gridWidth) // 2
    deltaY = (topLeft.nodeDistances[targetNodeName].distance + bottomLeft.nodeDistances[targetNodeName].distance - gridWidth) // 2
    targetXCoordinate = topLeft.coordinates[0] + deltaX
    targetYCoordinate = topLeft.coordinates[1] + deltaY
    print(targetXCoordinate, targetYCoordinate)
    print(id1Coords)
                
