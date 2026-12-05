import sys

def pushNumber(display, numbers):
    if display == 0:
        return numbers[0]
    else:
        return display * 10 + numbers[0]

def timesNumber(display, numbers):
    return display * numbers[0]

def divideByNumber(display, numbers):
    return display // numbers[0]

def replaceNumber(display, numbers):
    return int(str(display).replace(str(numbers[0]), str(numbers[1])))

def toOctal(display, numbers=None):
    return int(f"{display:o}")

def backspace(display, numbers=None):
    displayString = str(display)
    if(len(displayString) == 1):
        return 0
    else:
        return int(displayString[:-1])

if __name__ == "__main__":
    validActions = []
    if(len(sys.argv) < 2):
        print("No filename was supplied, so running test cases")
        validActions = [
            [pushNumber, [9]],
            [timesNumber, [9]],
            [divideByNumber, [2]],
            [replaceNumber, [1, 9]],
            [toOctal, None],
            [backspace, None]
        ]
    else:
        validActions = [
            [toOctal, None],
            [pushNumber, [7]],
            [replaceNumber, [0, 5]],
            [timesNumber, [7]],
            [divideByNumber, [3]],
            [replaceNumber, [1, 9]],
            [timesNumber, [6]],
            [backspace, None],
            [pushNumber, [1]],
        ]

    validStates = {0}
    numberOldStates = 0
    while numberOldStates < len(validStates):
        numberOldStates = len(validStates)
        startingStates = validStates.copy()
        for startingState in startingStates:
            for action, numbers in validActions:
                proposedOutput = action(startingState, numbers)
                if proposedOutput <= 9999:
                    validStates.add(proposedOutput)
    # print(validStates)
    print(sum(validStates))