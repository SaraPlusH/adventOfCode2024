# AoC 2024
import copy
import re
import time

DAY = "5"       #Part 2
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"

first = {}
second = {}





def check(line, i):

    #if anything AFTER i should be BEFORE it, abort
    retValFirst = first.get(line[i])
    if (retValFirst != None):
        for j in range(i):
            if( line[j] in retValFirst):
                #print("ABORT ", line[i], "  ", line[j])
                return True   


    #if anything BEFORE i should be AFTER it, abort
    retValSec = second.get(line[i])
    if (retValSec != None):
         for k in range(i, len(line)):
              if( line[k] in retValSec):
                #print("ABORT ", line[i], "  ", line[k]) 
                return True

    return False


def recheck_first(line, i):

    #if anything AFTER i should be BEFORE it, abort
    retValFirst = first.get(line[i])
    if (retValFirst != None):
        for j in range(i):
            if( line[j] in retValFirst):
                #print("ABORT ", line[i], "  ", line[j])
                return (i, j) 
    return (-1, -1)


def recheck_second(line, i):

    #if anything BEFORE i should be AFTER it, abort
    retValSec = second.get(line[i])
    if (retValSec != None):
         for k in range(i, len(line)):
              if( line[k] in retValSec):
                #print("ABORT ", line[i], "  ", line[k]) 
                return (i, k)

    return (-1, -1)




def main():
    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    result_part1 = 0
    result_part2 = 0
    start = time.time()

    file = open(fileName, 'r')

    flag = True
    flagBreak = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()

            if(line == "--"): 
                flagBreak = False  #add this -- in place of the linebreak


            else:

                #fill in dictionaries
                if(flagBreak):
                    line = line.split("|")
                    
                    result_first = first.get(line[0])
                    result_second = second.get(line[1])

                    if(result_first != None):
                        result_first.append(line[1])
                        first[line[0]] = result_first
                    else:
                        first[line[0]] = [line[1]]


                    if(result_second != None):
                        result_second.append(line[0])
                        second[line[1]] = result_second
                    else:
                        second[line[1]] = [line[0]]


                #check the puzzle using dicts
                else:
                    line = line.split(",")

                    tempFlag = False
                    for i in range(len(line)):

                        #if anything AFTER i should be BEFORE it, abort
                        retValFirst = first.get(line[i])
                        if (retValFirst != None):
                            for j in range(i):
                                if( line[j] in retValFirst): 
                                    #print("ABORT ", line[i], "  ", line[j])
                                    tempFlag = True
                                    break    #move on to the next puzzle (need a flag?)

                        #if anything BEFORE i should be AFTER it, abort
                        retValSec = second.get(line[i])
                        if (retValSec != None):
                            for k in range(i, len(line)):
                                if( line[k] in retValSec):
                                    #print("ABORT ", line[i], "  ", line[k]) 
                                    tempFlag = True
                                    break      #move on to the next puzzle (need a flag?)
                    
                    #PART 1
                    if (not tempFlag):
                        #print("Success for ", line)
                        midpoint = len(line)//2
                        #print(line[midpoint])
                        result_part1 += int(line[midpoint])




                    #Too slow on real data when including Print Statements
                    #PART 2
                    else:
                        
                        x = 0
                        while x < len(line):

                            checkResult = recheck_first(line, x)
                            if(checkResult[0] == -1):

                                checkResult2 = recheck_second(line, x)
                                if(checkResult2[0] != -1):
                                    #do swap
                                    #print("Failed checkSecond: ", line, " at ", checkResult2[0], " & ", checkResult2[1])
                                    temp = line.pop(checkResult2[0])
                                    line.insert(checkResult2[1], temp)
                                    #print("Corrected to: ", line)

                                    #reset x since something was moved
                                    x = 0

                                #else if checkResult[0] == -1: then this x is correct, do nothing & move to next x
                                else: x += 1
                                
                            else:
                                #do swap
                                #print("Failed checkFirst: ", line, " at ", checkResult[0], " & ", checkResult[1])
                                temp = line.pop(checkResult[0])
                                line.insert(checkResult[1]-1, temp)
                                #print("Corrected to: ", line)

                                #reset x since something was moved
                                x = 0


                        midpoint = len(line)//2
                        #print("Add in ", line[midpoint])
                        result_part2 += int(line[midpoint])


    file.close()

    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result_part1)
    print("Part 2:", result_part2)
    print("Runtime: ", time.time() - start) #164.63559937477112 sec w/o prints


main()
