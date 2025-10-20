# AoC 2024
import time
import copy
import re

DAY = "19"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"

patterns = []
MAX_LENGTH = -1
checked = {}


def recursive( remain ):
    global patterns
    global checked
    global MAX_LENGTH

    #print("Starting with ", remain)

    #if the FULL string is in patterns, then it is possible, return True / 1
    if remain in patterns:
        #print("Success")
        return 1
    
    if checked.get(remain) == True:
        #print("Success")
        return 1
    elif checked.get(remain) == False:
        #print("failed")
        return 0



    #else: have never seen this string before
    # check if any starting portion is in patterns & recurse on remaining string
    checkLen = min(MAX_LENGTH, len(remain))
    #print(checkLen)

    for i in range(checkLen):
        #print("checking ", remain[:i+1])

        if(remain[:i+1] in patterns):

            if ( recursive( remain[i+1:] ) == 1 ):
                checked[remain] = True
                return 1

        #else: print(remain[:i+1], "not in patterns")

    checked[remain] = False
    return 0





def main():

    global patterns
    global checked
    global MAX_LENGTH

    #read in file
    if(TEST_DATA): 
        fileName = FILE_BASE + DAY + "_test" + FILE_END

    else: 
        fileName = FILE_BASE + DAY + FILE_END


    file = open(fileName, 'r')
    start = time.time()
    result_part1 = 0
    designs = []


    flag = True
    pFlag = False
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()

            if (not pFlag): 
                patterns = line.split(", ")
                file.readline()
                pFlag = True

            else:
                designs.append(line)

    file.close()


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")

    for p in patterns: MAX_LENGTH = max(len(p), MAX_LENGTH)

    for d in designs:
        result_part1 += recursive( d )
        print(d, ": ", result_part1)

    print("Part 1:", result_part1 )
    print("Running time: ", time.time() - start)


main()
