import sys

class QueueElement:
    def __init__(self, value, count, next=None):
        self.value = int(value)
        self.count = count
        self.next = next

    def __str__(self):
        return f"{self.value}, {self.count}"

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def insert(self, value, count):
        self.size += 1
        if(self.head == None):
            self.head = QueueElement(value, count)
            return
        if(count > self.head.count): #replace the head
            self.head = QueueElement(value, count, self.head)
            return
        currentElement = self.head
        while currentElement.next != None and currentElement.next.count > count: #proceed later in the queue
            currentElement = currentElement.next
        currentElement.next = QueueElement(value, count, currentElement.next) #insert after currentElement

    def __str__(self):
        output = "{"
        currentElement = self.head
        while currentElement != None:
            output += str(currentElement) + " | "
            currentElement = currentElement.next
        return output + "}"

    def get(self, index):
        if(index >= self.size):
            raise IndexError
        currentElement = self.head
        for i in range(index):
            currentElement = currentElement.next
        return currentElement


def main(filename):
    try:
        with open(filename, 'r') as inputfile:
            lines = [line.strip() for line in inputfile.readlines()]
    except:
        print(f"Error reading file: {filename}")
        exit()
    frequencyCounts = {}
    for line in lines:
        frequencyCounts[line] = frequencyCounts.get(line, 0) + 1
    myList = LinkedList()
    for value, count in frequencyCounts.items():
        myList.insert(value, count)
    print(myList)
    size = myList.size
    print(myList.get(size-3).value * myList.get(size-2).value * myList.get(size-1).value)

    

if __name__ == "__main__":
    if(len(sys.argv) < 2):
        print("Usage: supply the input filename when running this program as an argument")
        main("day1/sample.txt")
        exit()
    main(sys.argv[1])
