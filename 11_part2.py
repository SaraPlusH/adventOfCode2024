# AoC 2024
import time
import copy
import re

DAY = "11"      #Part 2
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

    count = 75  #part 2
    stoneNum = {}       # Display : Count

    #initialize lists
    for ii in range(len(stones)):
        if( stoneNum.get(stones[ii]) == None ):
            stoneNum[stones[ii]] = 1
        else: 
            val = stoneNum.get(stones[ii])
            val += 1
            stoneNum[stones[ii]] = val
    

    for i in range(1, count+1):

        temp = {}

        for jj in stoneNum:
            
            curr = stoneNum.get(jj)

            if( jj == "0" ):
                newVal = "1"
                if( temp.get(newVal) == None ): temp[newVal] = curr
                else: 
                    val = temp.get(newVal)
                    val += curr
                    temp[newVal] = val
            
            elif( (len(jj) % 2) == 0 ):

                newVal = str(int(jj[:(len(jj)//2)]))
                if( temp.get(newVal) == None ): temp[newVal] = curr
                else: 
                    val = temp.get(newVal)
                    val += curr
                    temp[newVal] = val

                newVal = str(int(jj[(len(jj)//2):]))
                if( temp.get(newVal) == None ): temp[newVal] = curr
                else: 
                    val = temp.get(newVal)
                    val += curr
                    temp[newVal] = val

            else:
                newVal = (str(int(jj) * 2024))
                if( temp.get(newVal) == None ): temp[newVal] = curr
                else: 
                    val = temp.get(newVal)
                    val += curr
                    temp[newVal] = val


        stoneNum.clear()
        stoneNum = dict(temp)
        temp.clear()
        #print(i)

    #Part 2
    result_part2 = 0
    for kk in stoneNum: result_part2 += stoneNum.get(kk)


    print("Part 2:", result_part2, " after ", count, " blinks" )
    print("Runtime: ", time.time() - start)                   #0.2711169719696045 seconds


main()
