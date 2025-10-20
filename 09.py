# AoC 2024
import time
import copy
import re

DAY = "9"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"



def main():

    start = time.time()

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')
    map = []

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            map = list(line)

    string = []
    dots = []
    nums = []
    for i in range(len(map)):
        if(i % 2):
            for j in range(int(map[i])):
                string.append(".")
            dots.append(int(map[i]))
        else:
            for j in range(int(map[i])):
                string.append( i // 2)
            nums.append(int(map[i]))

    file.close()

    part2 = copy.deepcopy(string)
    
    #part 1
    endIndex = len(string)-1
    for j in range(len(string)):
        if string[j] == ".":
            string[j] = string[endIndex]
            string[endIndex] = "."
            while(string[endIndex] == "." ):
                endIndex -= 1
        
        if(endIndex <= j): break
    
    checksum_part1 = 0
    for k in range(len(string)):
        if(string[k] == "."): break
        else: checksum_part1  += ( k * string[k] )


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", checksum_part1 )                         #0.1541273593902588 seconds



    #Part 2
    #dots : there are x # of .
    #nums : there are y # of index
    x = len(nums)-1
    #for x in range(len(nums)-1, -1, -1):
    while(x >= 0):
        for y in range(len(dots)):
            if (nums[x] <= dots[y]):

                swapCount = nums[x]

                #move num forwards & dots backwards in part2
                #get start index, where to start putting #
                startIndex = 0
                for a in range(y+1): startIndex += nums[a]
                for b in range(y): startIndex += dots[b]

                #get end index, where to start putting .
                endIndex = 0
                for c in range(x): endIndex += nums[c]
                for d in range(x): endIndex += dots[d]


                #make sure you're not moving the block backwards
                if( endIndex <= startIndex ): break

                for z in range(swapCount):
                    part2[startIndex] = part2[endIndex]
                    part2[endIndex] = "."
                    startIndex += 1
                    endIndex += 1
    

                #update dots[] :: sub # of dots replaced
                dots[y] -= nums[x]

                #insert 0 into dots (indicate LACK of space between old# & newly inserted #)
                dots.insert(y, 0)

                #insert new . (swapCount) where old # were removed
                dots[x] += swapCount

                #insert #count into nums (indicate new num block, instead of adding into old num block)
                nums.insert(y+1, nums[x])

                x += 1

                break   #out of dots loop

        x -= 1

    checksum_part2 = 0
    for kk in range(len(part2)):
        if(part2[kk] != "."): checksum_part2  += ( kk * part2[kk] )

    #Part 2
    print("Part 2:", checksum_part2 )
    print("Runtime: ", time.time() - start)                   #28.65094232559204 seconds


main()
