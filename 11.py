# AoC 2024
import time
import copy
import re

DAY = "11"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"



def main():

    start = time.time()

    #read in file
    if(TEST_DATA): 
        fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: 
        fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')

    stones = []

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            stones = line.split(" ")

    file.close()
    
    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")

    count = 25  #part 1
    count = 75  #part 2

    for i in range(1, count+1):
        print(i)

        j = 0
        while (j < len(stones)):
            if int(stones[j]) == 0: 
                stones[j] = "1"

            elif ((len(stones[j]) % 2) == 0): 
                temp = stones[j]
                stones[j] = str(int(temp[:(len(temp)//2)]))
                j += 1                
                stones.insert(j, str(int(temp[(len(temp)//2):])))

            else: 
                stones[j] = str(int(stones[j]) * 2024)
            
            j += 1


    #Part 2
    if(count == 25): print("Part 1:", len(stones))        #1.58370041847229 seconds
    else: print("Part 2:", len(stones) )

    print("Runtime: ", time.time() - start)                   #28.65094232559204 seconds


main()
