# AoC 2024
import copy
import re

DAY = "5"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"












def main():
    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    first = {}
    second = {}
    result_part1 = 0
    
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
                flagBreak = False  #add this - in place of the linebreak
                print(first)
                print(second)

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
                    print(line)

                    tempFlag = False

                    for i in range(len(line)):
                        print(line[i])

                        #if anything AFTER i should be BEFORE it, abort
                        retValFirst = first.get(line[i])
                        if (retValFirst != None):
                            for j in range(i):
                                if( line[j] in retValFirst): 
                                    print("ABORT ", line[i], "  ", line[j])
                                    tempFlag = True
                                    break    #move on to the next puzzle (need a flag?)


                        #if anything BEFORE i should be AFTER it, abort
                        retValSec = second.get(line[i])
                        if (retValSec != None):
                            for k in range(i, len(line)):
                                if( line[k] in retValSec):
                                    print("ABORT ", line[i], "  ", line[k]) 
                                    tempFlag = True
                                    break      #move on to the next puzzle (need a flag?)
                    

                    if (not tempFlag):
                        midpoint = len(line)//2
                        print(line[midpoint])
                        result_part1 += int(line[midpoint])
                                    





                            





    file.close()

    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result_part1)


main()
