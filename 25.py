# AoC 2024
import time
import copy
import re

DAY = "25"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


map = []
boundary = "#"



def main():

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')
    start = time.time()
    result = 0

    lock = []
    keys = []

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line1 = line.strip()

            line = file.readline()
            line2 = line.strip()

            line = file.readline()
            line3 = line.strip()

            line = file.readline()
            line4 = line.strip()

            line = file.readline()
            line5 = line.strip()

            line = file.readline()
            line6 = line.strip()

            line = file.readline()
            #line7 = line.strip()

            item = []
            for i in range(5):
                count = 0
                if line2[i] == '#': count += 1
                if line3[i] == '#': count += 1
                if line4[i] == '#': count += 1
                if line5[i] == '#': count += 1
                if line6[i] == '#': count += 1
                #if line7[i] == '#': count += 1
            
                item.append(count)
            
            if(line1[0] == '#'): lock.append(item)
            else: keys.append(item)
            
            line = file.readline()  #Skip blank inbetween

    file.close()

   

    for j in lock:
        for k in keys:

            flagBreak = False
            for m in range(len(k)):
                if ((k[m] + j[m]) > 5): 
                    flagBreak = True
                    break
            
            if not flagBreak: result += 1



    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result )                         
    print("Running time: ", time.time() - start)        #0.024680376052856445


main()
