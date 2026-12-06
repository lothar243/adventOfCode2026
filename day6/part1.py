import sys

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

    # def distanceFrom(self, other):
    #     neighborMap = {}
    #     travelQueue = [NodeDistance(self, 0)]
    #     while len(travelQueue) != 0:
    #         node, distance = travelQueue.pop(0).unpack()
    #         if(node.name not in neighborMap):
    #             neighborMap[node.name] = NodeDistance(node, distance)
    #             for neighbor in node.adjacent:
    #                 travelQueue.append(NodeDistance(neighbor, distance + 1))
    #         if(node == other):
    #             return distance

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

    # adjacencies = {}
    # for line in lines:
    #     first, others = line.split("-")
    #     first = int(first)
    #     others = [int(other) for other in others.split(",")]
    #     for other in others:
    #         print(f"{first} and {other}")
    #         firstAdjacentList = adjacencies.get(first, [])
    #         firstAdjacentList.append(other)
    #         adjacencies[first] = firstAdjacentList
    #         otherAdjacentList = adjacencies.get(other, [])
    #         otherAdjacentList.append(first)
    #         adjacencies[other] = otherAdjacentList
    # print(adjacencies)

    net = Net()
    for line in lines:
        firstName, others = line.split("-")
        firstNode = net.get(firstName)
        otherNodes = [net.get(otherName) for otherName in others.split(",")]
        for otherNode in otherNodes:
            firstNode.addAdjacency(otherNode)
    corners = net.getCorners()
    # I want to get the node that is equidistant from two adjacent nodes, with distance equal to half the max distance
    firstCorner = corners[0]
    maxDistance, farCorner = firstCorner.markDistances()
    if corners[1] != farCorner:
        nextCorner = corners[1]
    else:
        nextCorner = corners[2]
    nextCorner.markDistances()
    halfDistance = maxDistance // 2
    diagonalNodes = [nd.node for name, nd in firstCorner.nodeDistances.items() if nd.distance == halfDistance]
    for node in diagonalNodes:
        nd = nextCorner.nodeDistances[node.name]
        if nd.distance == halfDistance:
            print(nd.node.name)