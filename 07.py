# AoC 2024
import time
import copy
import re

DAY = "7"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


#addins = remaining list of #s to add or mult
#solution = what we're looking for (before : value)
#curr = current result
#part2 = False, only calc for part1; True, also calc for part2
def recurse(addins, solution, curr, part2):

    #overshot wanted solution, can't be right (no matter how many inputs left)
    if (solution < curr): return False

    #All values used & got the right number
    if (( len(addins) == 0) and (solution == curr)):
        #print("Returning True for ", solution)
        return True
    
    #all values used & !get right number
    elif( len(addins) == 0 ): return False


    #didn't overshoot and still have inputs to pull in
    nextVal = int(addins.pop(0))

    if  (recurse(copy.deepcopy(addins), solution, curr + nextVal, part2)): return True
    elif(recurse(copy.deepcopy(addins), solution, curr * nextVal, part2)): return True
    elif(part2): return recurse(copy.deepcopy(addins), solution, int(str(curr) + str(nextVal)), part2)

    return False




def main():

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')

    result_part1 = 0
    result_part2 = 0
    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            line = line.split(": ")
            solution = int(line[0])
            inputs = line[1].split(" ")

            test = int(inputs.pop(0))
            if(recurse(copy.deepcopy(inputs), solution, test, False)): result_part1 += solution
            if(recurse(copy.deepcopy(inputs), solution, test, True)): result_part2 += solution            


    file.close()
    start = time.time()


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result_part1 )
    print("Part 2:", result_part2)
    print("Runtime: ", time.time() - start) 


main()
